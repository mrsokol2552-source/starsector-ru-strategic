package ru.starsector.localization;

import com.fs.starfarer.api.combat.ShipVariantAPI;
import com.fs.starfarer.api.campaign.CampaignClockAPI;
import java.util.Locale;
import java.util.Map;

public final class DisplayText {
    private DisplayText() {}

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
