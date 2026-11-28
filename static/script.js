
const chatForm = document.getElementById("chat-form");

const submitButton = document.getElementById("submit-button");

const loadingMessage = document.getElementById("loading-message");

chatForm.addEventListener("submit", function() {

    loadingMessage.style.display = "block";

    submitButton.disabled = true;

    submitButton.innerText = "Please wait...";

});
