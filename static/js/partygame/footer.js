document.addEventListener("DOMContentLoaded", function () {

    const footerPlaceholder = document.getElementById("footer-placeholder");

    if (!footerPlaceholder) {
        console.warn("PartyGame footer placeholder not found.");
        return;
    }

    fetch("/partygame/footer")
        .then(response => {
            if (!response.ok) {
                throw new Error("Could not load footer.");
            }

            return response.text();
        })
        .then(html => {
            footerPlaceholder.innerHTML = html;
        })
        .catch(error => {
            console.error("Footer loading error:", error);
        });

});