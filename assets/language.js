(() => {
    if (typeof whatsClipTranslations === "undefined")
        return;
    const picker = document.getElementById("site-language");
    const storageKey = "whatsclip.language";

    function browserLanguage() {
        const preferences = navigator.languages?.length ? navigator.languages : [navigator.language];
        for (const tag of preferences) {
            try {
                const locale = new Intl.Locale(tag);
                if (locale.language === "zh" && locale.maximize().script === "Hans")
                    return "zh-Hans";
                if (locale.language === "pt")
                    return "pt-PT";
                if (locale.language === "en" || Object.hasOwn(whatsClipTranslations, locale.language))
                    return locale.language;
            } catch { }
        }
        return "en";
    }

    // Keep the original inline elements so release updates, links and code survive a switch.
    const messages = Array.from(document.querySelectorAll("[data-i18n]"), element => ({
        element,
        key: element.dataset.i18n,
        english: [...element.childNodes],
        slots: [...element.children]
    }));
    const attributes = [];
    for (const [marker, name] of [
        ["data-i18n-alt", "alt"], ["data-i18n-label", "aria-label"], ["data-i18n-content", "content"]
    ]) {
        for (const element of document.querySelectorAll(`[${marker}]`))
            attributes.push({ element, name, key: element.getAttribute(marker), english: element.getAttribute(name) });
    }

    function applyLanguage() {
        const language = picker.value === "auto" ? browserLanguage() : picker.value;
        if (document.documentElement.lang === language)
            return;
        const translation = whatsClipTranslations[language];
        for (const { element, key, english, slots } of messages) {
            const value = translation?.[key];
            if (value === undefined)
                element.replaceChildren(...english);
            else if (!slots.length)
                element.textContent = value;
            else {
                const parts = value.split(/\{(\d+)\}/);
                element.replaceChildren(...parts.map((part, i) => i % 2 ? slots[Number(part) - 1] : part));
            }
        }
        for (const { element, name, key, english } of attributes)
            element.setAttribute(name, translation?.[key] ?? english);
        document.documentElement.lang = language;
        document.dispatchEvent(new Event("whatscliplanguagechange"));
    }

    function restoreChoice() {
        try {
            const saved = localStorage.getItem(storageKey);
            picker.value = Array.from(picker.options).some(option => option.value === saved) ? saved : "auto";
        } catch { }
        applyLanguage();
    }

    picker.addEventListener("change", () => {
        try {
            if (picker.value === "auto")
                localStorage.removeItem(storageKey);
            else
                localStorage.setItem(storageKey, picker.value);
        } catch { }
        applyLanguage();
    });
    window.addEventListener("languagechange", applyLanguage);
    window.addEventListener("pageshow", event => {
        if (event.persisted)
            restoreChoice();
    });
    restoreChoice();
    picker.closest("label").hidden = false;
})();
