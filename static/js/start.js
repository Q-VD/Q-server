document.addEventListener("DOMContentLoaded", function () {
    const welcomeMessage = document.getElementById("welcome-message");
    const currentDate = document.getElementById("current-date");
    const todayLongDate = document.getElementById("today-long-date");
    const currentTime = document.getElementById("current-time");

    const quickNote = document.getElementById("quick-note");
    const saveNoteButton = document.getElementById("save-note");
    const noteStatus = document.getElementById("note-status");

    const noteStorageKey = "personalDashboardQuickNote";

    function updateDateAndTime() {
        const now = new Date();
        const hour = now.getHours();

        let greeting = "Welkom";

        if (hour >= 6 && hour < 12) {
            greeting = "Goedemorgen";
        } else if (hour >= 12 && hour < 18) {
            greeting = "Goedemiddag";
        } else if (hour >= 18 && hour < 23) {
            greeting = "Goedenavond";
        } else {
            greeting = "Goedenacht";
        }

        welcomeMessage.textContent = greeting + "!";

        currentDate.textContent = now.toLocaleDateString("nl-BE", {
            weekday: "long",
            day: "numeric",
            month: "long",
            year: "numeric"
        });

        todayLongDate.textContent = now.toLocaleDateString("nl-BE", {
            weekday: "long",
            day: "numeric",
            month: "long",
            year: "numeric"
        });

        currentTime.textContent = now.toLocaleTimeString("nl-BE", {
            hour: "2-digit",
            minute: "2-digit",
            second: "2-digit"
        });
    }

    // Laad de eerder bewaarde snelle notitie.
    try {
        quickNote.value = localStorage.getItem(noteStorageKey) || "";
    } catch (error) {
        noteStatus.textContent =
            "Opslag is niet beschikbaar in deze browser.";
    }

    // Bewaar de notitie wanneer de gebruiker op de knop klikt.
    saveNoteButton.addEventListener("click", function () {
        try {
            localStorage.setItem(noteStorageKey, quickNote.value);
            noteStatus.textContent = "Je notitie is bewaard in deze browser.";
        } catch (error) {
            noteStatus.textContent =
                "De notitie kon niet worden bewaard.";
        }
    });

    updateDateAndTime();

    // Werk de klok elke seconde bij.
    setInterval(updateDateAndTime, 1000);
});