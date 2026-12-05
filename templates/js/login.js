"use strict";

// TIJDELIJKE LOGIN VOOR HET DESIGN
// Vervang deze gegevens door je eigen testgegevens.
const testAccount = {
    email: "test@cocktailbar.be",
    password: "Test1234!"
};

// Formulierelementen ophalen
const loginForm = document.getElementById("login-form");
const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");
const loginMessage = document.getElementById("login-message");

loginForm.addEventListener("submit", function (event) {
    // Voorkom dat de pagina opnieuw laadt
    event.preventDefault();

    // Ingevoerde gegevens ophalen
    const email = emailInput.value.trim();
    const password = passwordInput.value;

    // Oude melding wissen
    loginMessage.textContent = "";
    loginMessage.className = "";

    // Gegevens controleren
    if (
        email === testAccount.email &&
        password === testAccount.password
    ) {
        loginMessage.textContent = "Succesvol ingelogd!";
        loginMessage.classList.add("success");

        // Tijdelijke doorverwijzing na 1 seconde
        setTimeout(function () {
            window.location.href = "http://79.76.119.48:5000/dashboard";
        }, 1000);

    } else {
        loginMessage.textContent =
            "Ongeldig e-mailadres of wachtwoord.";

        loginMessage.classList.add("error");

        // Wachtwoordveld leegmaken
        passwordInput.value = "";
        passwordInput.focus();
    }
});
