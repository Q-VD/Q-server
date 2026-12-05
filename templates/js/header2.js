document.addEventListener("DOMContentLoaded", function () {
    fetch("templates/includes/header2.html")
    .then(response => response.text())
    .then(data => {
        document.getElementById("header-placeholder").innerHTML = data;

        // Get title out of body tag
        const title = document.body.dataset.title;
        const titleElement = document.getElementById("page-title");
        if (title && titleElement) {
            titleElement.textContent = title;
        }
    });
});