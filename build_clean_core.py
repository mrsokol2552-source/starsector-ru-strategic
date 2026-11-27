"""Build the currently reviewed localization overlay from a clean RC9 core."""

import argparse
from collections import Counter
import csv
from io import StringIO
import json
from pathlib import Path
import re

from campaign_text import CAMPAIGN_API, CAMPAIGN_CLASSES
from catalog import TABLE_COLUMNS, csv_entries
from clean_text import CLEAN_TOOLTIPS, START_OPTIONS, START_TEXT, START_TOOLTIPS
from combat_text import CLASSES as COMBAT_UI, TOKENS, indexed_tutorial
from data_text import STRINGS, TIPS
from display_hooks import DIALOG, TARGETS, compile_helpers, display_hooks
from interface_text import API_CLASSES, CLASSES
from hud_text import API as HUD_API, CLASSES as HUD
from fleet_terms import BY_ID, BY_SOURCE
from manual_text import MANUAL_HASHES, render_manual
from missions import render_missions
from locale_data import apply_csv, apply_display_strings
from logistics_ui import CLASSES as LOGISTICS_UI
from intel_ui import API_CLASSES as INTEL_API, API_HOOK_TARGETS as INTEL_API_TARGETS
from intel_ui import CLASSES as INTEL_UI, OBF_HOOK_TARGETS as INTEL_TARGETS, apply_hooks as intel_hooks
from notification_ui import CLASSES as NOTIFICATIONS, API_CLASSES as API_NOTIFICATIONS
from refit_ui import CLASSES as REFIT_UI, API_CLASSES as REFIT_API
from ui_text import reviewed as reviewed_ui
from colony_ui import CLASSES as COLONY_UI, API_CLASSES as COLONY_API
from base_ui_extra import reviewed as additional_ui
from sector_terms import render_sector
from strategic_ui import CLASSES as STRATEGIC_UI, API_CLASSES as STRATEGIC_API, API_TARGETS as STRATEGIC_API_TARGETS
from variant_text import render_variants
from patch import FILES, TOKEN, atomic_write, digest, fit_fonts, keep_placeholders, patch_jar, patch_json, require
from reviewed_core import NAMES, select
from table_patch import render_table

EXPECTED = {
    "starfarer_obf.jar": FILES["starfarer_obf.jar"],
    "starfarer.api.jar": FILES["starfarer.api.jar"],
    "data/strings/tips.json": "a7a05bfa76f7ef72a9ad080b5b968b60bd5e8c1ccb37b26553baab1d01301529",
    "data/strings/strings.json": "5b876dc26b22c767eadecddecf5b5ec1303cd255a468a7f84c9dbd31e12d1f02",
    "data/strings/tooltips.json": "211e7a417a35d3c33b8b98e305d006abc8e04392769563c41728009bb10ae289",
    "data/campaign/rules.csv": "b855f9e32d94f4053a6b850b59cb28295622d94637e8db0c1ab33d7555137c92",
}

SECTION = re.compile(r'^\s*"(\w+)"\s*:\s*\{')
OPTION = re.compile(r"(?P<prefix>[ \t]*-?\d+:(?P<key>ngc\w+):)(?P<label>.*)")
TOOLTIP = re.compile(r'(?P<prefix>SetTooltip (?P<key>ngc\w+)\s+)(?P<value>".*")')


def patch_tooltips(data):
    sections = []
    done = set()
    out = []
    for line in data.decode("utf-8").splitlines(keepends=True):
        trimmed = line.lstrip()
        if trimmed.startswith("}") and sections:
            sections.pop()
        if section := SECTION.match(line):
            sections.append(section[1])
        elif trimmed.startswith('"'):
            tokens = list(TOKEN.finditer(line))
            if len(tokens) == 2:
                key = ".".join((*sections, json.loads(tokens[0].group())))
                if key in CLEAN_TOOLTIPS:
                    require(key not in done, f"Duplicate tooltip: {key}")
                    done.add(key)
                    before = json.loads(tokens[1].group())
                    after = fit_fonts(CLEAN_TOOLTIPS[key])
                    keep_placeholders(before, after)
                    line = (line[:tokens[1].start()] + json.dumps(after, ensure_ascii=False)
                            + line[tokens[1].end():])
        out.append(line)
    require(done == set(CLEAN_TOOLTIPS), f"Missing tooltips: {set(CLEAN_TOOLTIPS) - done}")
    return "".join(out).encode("utf-8")


def patch_start(data):
    # Keep the legacy non-UTF-8 bytes. The game treats them as replacement characters.
    text = data.decode("utf-8", errors="surrogateescape")
    lines = list(StringIO(text, newline=""))
    reader = csv.reader(StringIO(text, newline=""))
    header = next(reader)
    id_col, script, prose, options = [header.index(key) for key in ("id", "script", "text", "options")]
    start = reader.line_num
    out = lines[:start]
    expected = [header]
    seen_text, seen_options, seen_tooltips = set(), set(), set()

    for row in reader:
        end = reader.line_num
        original = row.copy()
        if len(row) > options:
            name = row[id_col]
            if name in START_TEXT:
                require(not name in seen_text, f"Duplicate new-game text: {name}")
                seen_text.add(name)
                keep_placeholders(row[prose], START_TEXT[name])
                row[prose] = fit_fonts(START_TEXT[name])
            if name.startswith("ngc"):
                labels = []
                for line in row[options].split("\r\n"):
                    match = OPTION.fullmatch(line)
                    if match and match["key"] in START_OPTIONS:
                        key = match["key"]
                        seen_options.add(key)
                        replacement = START_OPTIONS[key]
                        if key == "ngcSpacer" and name.endswith("Ext"):
                            replacement = "Космолётчик с разбитым шаттлом и обязательствами перед общиной (очень сложно)"
                        keep_placeholders(match["label"], replacement)
                        line = match["prefix"] + fit_fonts(replacement)
                    labels.append(line)
                row[options] = "\r\n".join(labels)
            if name in START_TOOLTIPS:
                script_lines = []
                wanted = START_TOOLTIPS[name]
                for line in row[script].split("\r\n"):
                    match = TOOLTIP.fullmatch(line)
                    if match and match["key"] in wanted:
                        key = match["key"]
                        require((name, key) not in seen_tooltips, f"Duplicate starting tooltip: {name}/{key}")
                        seen_tooltips.add((name, key))
                        keep_placeholders(match["value"], wanted[key])
                        line = match["prefix"] + json.dumps(fit_fonts(wanted[key]), ensure_ascii=False)
                    script_lines.append(line)
                row[script] = "\r\n".join(script_lines)
            if name in ("ngcMercPicked", "ngcKitePicked"):
                row[script] = (row[script].replace('"Acquired level 1 officer"', '"К вам присоединился офицер 1-го уровня"')
                               .replace('"level 1 officer"', '"офицер 1-го уровня"'))

        if row == original:
            out.extend(lines[start:end])
        else:
            stream = StringIO(newline="")
            csv.writer(stream, lineterminator="\r\n").writerow(row)
            out.append(stream.getvalue())
        expected.append(row)
        start = end

    require(seen_text == set(START_TEXT), f"Missing starting prose: {set(START_TEXT) - seen_text}")
    require(seen_options == set(START_OPTIONS), f"Missing starting options: {set(START_OPTIONS) - seen_options}")
    wanted_tooltips = {(rule, option) for rule, labels in START_TOOLTIPS.items() for option in labels}
    require(seen_tooltips == wanted_tooltips, f"Missing starting tooltips: {wanted_tooltips - seen_tooltips}")
    result = "".join(out)
    require(list(csv.reader(StringIO(result, newline=""))) == expected, "Prepared rules failed the CSV check")
    return result.encode("utf-8", errors="surrogateescape")


def localized_hooks(name, pool, body, pool_count, appended, constants):
    pool, body = display_hooks(name, pool, body, pool_count, appended, constants)
    return intel_hooks(name, pool, body, pool_count, appended, constants)


def build(core, output):
    source = {}
    for rel, expected in EXPECTED.items():
        data = (core / rel).read_bytes()
        require(digest(data) == expected, f"Unexpected clean RC9 file: {rel}")
        source[rel] = data
    classes = CLASSES | CAMPAIGN_CLASSES
    for name, replacements in additional_ui("starfarer_obf.jar", source["starfarer_obf.jar"]).items():
        classes[name] = replacements | classes.get(name, {})
    for group in (reviewed_ui("starfarer_obf.jar", source["starfarer_obf.jar"]),
                  COMBAT_UI, HUD, indexed_tutorial(source["starfarer_obf.jar"]), STRATEGIC_UI, LOGISTICS_UI, COLONY_UI, REFIT_UI, INTEL_UI, NOTIFICATIONS):
        for name, replacements in group.items():
            classes[name] = classes.get(name, {}) | replacements
    api = API_CLASSES | CAMPAIGN_API
    for name, replacements in additional_ui("starfarer.api.jar", source["starfarer.api.jar"]).items():
        api[name] = replacements | api.get(name, {})
    for name, replacements in reviewed_ui("starfarer.api.jar", source["starfarer.api.jar"]).items():
        api[name] = replacements | api.get(name, {})
    for name, replacements in HUD_API.items():
        api[name] = api.get(name, {}) | replacements
    for group in (STRATEGIC_API, REFIT_API, INTEL_API, API_NOTIFICATIONS):
        for name, replacements in group.items():
            api[name] = api.get(name, {}) | replacements
    for name, replacements in COLONY_API.items():
        api[name] = api.get(name, {}) | replacements
    token_class = "api/impl/campaign/CoreRuleTokenReplacementGeneratorImpl"
    api[token_class] = api.get(token_class, {}) | TOKENS
    processed = {
        "starfarer_obf.jar": patch_jar(source["starfarer_obf.jar"], classes,
                                       helpers=compile_helpers(core), hook_targets=TARGETS | INTEL_TARGETS,
                                       hooks=localized_hooks),
        "starfarer.api.jar": patch_jar(source["starfarer.api.jar"], api, hook_targets={DIALOG, *STRATEGIC_API_TARGETS, *INTEL_API_TARGETS},
                                       hooks=localized_hooks),
        "data/strings/tips.json": patch_json(source["data/strings/tips.json"], tips=TIPS),
        "data/strings/strings.json": apply_display_strings(patch_json(source["data/strings/strings.json"], keyed=STRINGS)),
        "data/strings/tooltips.json": patch_tooltips(source["data/strings/tooltips.json"]),
        "data/campaign/rules.csv": patch_start(source["data/campaign/rules.csv"]),
    }
    processed.update(render_sector(core))
    processed.update(render_variants(core))
    processed.update(render_missions(core))
    for kind in MANUAL_HASHES:
        name = f"data/codex/spacers_manual_{kind}.txt"
        processed[name] = render_manual(kind, (core / name).read_bytes())
    files = set(NAMES) | {"data/campaign/rules.csv", "data/campaign/rules/askoniaCrisis2.csv"}
    files.update(file for file, _ in (*BY_ID, *BY_SOURCE))
    translations = select(
        row for name in sorted(files) for row in csv_entries(core, name, TABLE_COLUMNS[name])
    )
    seen = Counter()
    for name in sorted(files):
        source_data = processed[name] if name in processed else (core / name).read_bytes()
        rendered, count = render_table(source_data, name, TABLE_COLUMNS[name], translations, seen)
        if count:
            processed[name] = rendered
    require(set(translations) <= set(seen), f"Reviewed CSV references missing: {set(translations) - set(seen)}")
    print(f"Reviewed CSV references: {sum(seen.values())}")
    apply_csv(core, processed)

    for name, data in processed.items():
        atomic_write(output / name, data)
        print(f"{name} {digest(data)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path)
    parser.add_argument("output", type=Path)
    options = parser.parse_args()
    core = options.core.resolve(strict=True)
    output = options.output.resolve()
    require(output != core and not output.is_relative_to(core), "Build in a separate output directory")
    build(core, output)


if __name__ == "__main__":
    main()
