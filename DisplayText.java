package ru.starsector.localization;

import com.fs.starfarer.api.Global;
import com.fs.starfarer.api.combat.ShipVariantAPI;
import com.fs.starfarer.api.campaign.CampaignClockAPI;
import java.util.Locale;
import java.util.Map;

public final class DisplayText {
    private DisplayText() {}

    public static String intelFilter(String tag) {
        if (tag == null) return null;
        switch (tag) {
            case "All": return "Все";
            case "Bounties": return "Награды";
            case "Gates": return "Врата";
            case "Local": return "Местные";
            case "Military": return "Военные";
            case "Missions": return "Задания";
            case "Personal": return "Личные";
            case "Important": return "Важные";
            case "Fleet log": case "Fleet Log": return "Журнал флота";
            case "Exploration": return "Исследования";
            case "Major events": return "Крупные события";
            case "Story": return "Сюжет";
            case "Agreements": return "Договоры";
            case "Colonies": return "Колонии";
            case "Colony threats": return "Угрозы колониям";
            case "New": return "Новые";
            case "Strat. AI": case "Спрячься. ИИ": return "Стратегический ИИ";
            default: return tag;
        }
    }

    public static String petDisposition(String key) {
        if (key == null) return com.fs.starfarer.api.util.Misc.ucFirst(key);
        switch (key) {
            case "timid": return "Робкий";
            case "cautious": return "Осторожный";
            case "steady": return "Уравновешенный";
            case "aggressive": return "Агрессивный";
            case "reckless": return "Безрассудный";
            default: return com.fs.starfarer.api.util.Misc.ucFirst(key);
        }
    }

    private static final String[] PET_ADOPTION_COLUMNS = {"Питомец", "Возраст", "Цена"};

    public static String[] petAdoptionColumns() {
        return PET_ADOPTION_COLUMNS.clone();
    }

    public static float petAdoptionColumnWidth(int column, String font) {
        return Global.getSettings().computeStringWidth(PET_ADOPTION_COLUMNS[column], font);
    }

    public static String hudMonth(CampaignClockAPI clock) {
        int month = clock.getMonth();
        return month < 10 ? "0" + month : Integer.toString(month);
    }

    public static String factionName(String name, String organization) {
        return organization + " " + name;
    }

    public static StringBuilder appendWorld(StringBuilder type, String englishSuffix) {
        if (type.length() > 0 && Character.UnicodeScript.of(type.codePointBefore(type.length())) == Character.UnicodeScript.CYRILLIC) {
            return type;
        }
        return type.append(englishSuffix);
    }

    public static StringBuilder appendStoryKind(StringBuilder text, String kind) {
        return text.append("story".equalsIgnoreCase(kind) ? "сюжетное" : kind);
    }

    public static String factionExample(String faction, String ship, String verb, String article, String indefinite) {
        String forms = article.isEmpty() ? "без the" : article;
        return "Курьер «" + ship + "» сообщает: фракция «" + faction
                + "» взяла под контроль систему Корвус.\nАнглийские формы: " + forms + ", " + verb + ", " + indefinite + ".";
    }

    public static String difficulty(String value) {
        switch (value) {
            case "EASY": return "Лёгкая";
            case "MEDIUM": return "Средняя";
            case "HARD": return "Высокая";
            case "IMPOSSIBLE": return "Запредельная";
            case "VARIABLE": return "Переменная";
            default: return value;
        }
    }

    public static String variant(ShipVariantAPI variant) {
        String hull = variant.getHullSpec().getDesignation();
        if (hull == null || hull.isEmpty()) hull = variant.getHullSpec().getHullName();
        String fit = variant.getDisplayName();
        if (hull == null || hull.isEmpty()) return fit;
        if (fit == null || fit.isEmpty()) return hull;
        return hull + " (" + fit + ")";
    }

    public static String honorific(String value) {
        if ("Sir".equalsIgnoreCase(value)) return "Сэр";
        if ("Ma'am".equalsIgnoreCase(value)) return "Мэм";
        if ("Captain".equalsIgnoreCase(value)) return "Капитан";
        return value;
    }

    public static Object putHonorific(Map<String, String> values, String key, String title) {
        String label = honorific(title);
        if ("$playerSirOrMadam".equals(key) && !label.isEmpty()) {
            label = label.substring(0, 1).toLowerCase(Locale.ROOT) + label.substring(1);
        }
        return values.put(key, label);
    }
}
