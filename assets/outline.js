// A shared feature link opens its disclosure, including on a fresh visit.
(() => {
    function openFeature() {
        const feature = document.getElementById(location.hash.slice(1));
        if (feature instanceof HTMLDetailsElement)
            feature.open = true;
    }

    openFeature();
    window.addEventListener("hashchange", openFeature);
})();
