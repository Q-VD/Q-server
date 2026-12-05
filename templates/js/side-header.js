document.addEventListener("DOMContentLoaded", async () => {
    const placeholder = document.getElementById("side-header-placeholder");

    if (!placeholder) {
        return;
    }

    try {
        const response = await fetch("templates/includes/side-header.html");

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        placeholder.innerHTML = await response.text();

        document.body.classList.add("has-side-header");

        const currentPath = window.location.pathname;

        document.querySelectorAll(".side-header").forEach(link => {
            const linkPath = new URL(
                link.href,
                window.location.origin
            ).pathname;

            if (linkPath === currentPath) {
                link.classList.add("active");
                link.setAttribute("aria-current", "page");
            }
        });

    } catch (error) {
        console.error("side-header laden mislukt:", error);
    }
});
