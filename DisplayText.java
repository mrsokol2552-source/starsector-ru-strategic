package ru.starsector.localization;

import com.fs.starfarer.api.combat.ShipVariantAPI;
import java.util.Locale;
import java.util.Map;

public final class DisplayText {
    private DisplayText() {}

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
