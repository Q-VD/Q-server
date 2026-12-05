
document.addEventListener("DOMContentLoaded", function () {

    const elements = document.querySelectorAll(
        ".q-section, .q-card, .q-project-card, .q-footer"
    );

    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        return;
    }

    elements.forEach(function (element) {
        element.classList.add("q-reveal");
    });

    const observer = new IntersectionObserver(
        function (entries, observer) {

            entries.forEach(function (entry) {

                if (entry.isIntersecting) {

                    entry.target.classList.add("q-visible");
                    observer.unobserve(entry.target);

                }

            });

        },
        {
            threshold: 0.10
        }
    );

    elements.forEach(function (element, index) {

        if (
            element.classList.contains("q-card") ||
            element.classList.contains("q-project-card")
        ) {
            element.style.transitionDelay =
                (index % 3) * 100 + "ms";
        }

        observer.observe(element);

    });

});
