package ru.starsector.localization;

import com.fs.starfarer.api.loading.WeaponSpecAPI;

/** Localize the role printed on a weapon card without changing the spec used by the Codex and mods. */
public final class WeaponLabels {
    private WeaponLabels() {}

    public static String role(WeaponSpecAPI spec) {
        return label(spec.getPrimaryRoleStr());
    }

    public static String label(String role) {
        if (role == null) return null;
        if (role.endsWith(" (Fighter)")) {
            String base = role.substring(0, role.length() - " (Fighter)".length());
            return label(base) + " (истребитель)";
        }
        if (role.endsWith(" (Area)")) {
            String base = role.substring(0, role.length() - " (Area)".length());
            return label(base) + " (по площади)";
        }
        switch (role) {
            case "Anti Armor": return "Против брони";
            case "Anti Engine": return "Против двигателей";
            case "Anti Fighter": return "Против истребителей";
            case "Anti Shield": return "Против щитов";
            case "Anti Shield Torpedo": return "Противощитовая торпеда";
            case "Anti Small Craft": return "Против малых целей";
            case "Assault / Finisher": return "Штурм и добивание";
            case "Finisher": return "Добивание";
            case "General": return "Универсальное";
            case "General / Point Defense": return "Универсальное / ПВО";
            case "Guided Torpedo": return "Управляемая торпеда";
            case "Long Range Support": return "Дальняя огневая поддержка";
            case "Missile": return "Ракетное";
            case "Point Defense": return "ПВО";
            case "Pressure": return "Постоянное огневое давление";
            case "Pressure / Anti Fighter": return "Огневое давление / против истребителей";
            case "Special": return "Особое";
            case "Strike": return "Ударное";
            case "Suppression": return "Подавление";
            case "Suppression / Point Defense": return "Подавление / ПВО";
            case "Torpedo": return "Торпеда";
            default: return role;
        }
    }
}
