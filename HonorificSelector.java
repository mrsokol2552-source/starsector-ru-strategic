package ru.starsector.localization;

import com.fs.starfarer.ui.returnsuper;
import java.util.ArrayList;
import java.util.List;

/** Present localized labels while keeping the original values in campaign saves. */
public final class HonorificSelector extends returnsuper {
    public HonorificSelector(float width, String selected, List<String> options, String font) {
        super(width, DisplayText.honorific(selected), displayOptions(options), font);
    }

    private static List<String> displayOptions(List<String> options) {
        List<String> labels = new ArrayList<>(options.size());
        for (String option : options) {
            labels.add(DisplayText.honorific(option));
        }
        return labels;
    }

    public String getCanonical() {
        String label = super.getSelected();
        if ("Сэр".equals(label)) return "Sir";
        if ("Мэм".equals(label)) return "Ma'am";
        if ("Капитан".equals(label)) return "Captain";
        return label;
    }

    public void setCanonical(String value) {
        super.setSelected(DisplayText.honorific(value));
    }
}
