const localInput = document.querySelector("#localNote");
const sessionInput = document.querySelector("#sessionNote");
const localStatus = document.querySelector("#localStatus");
const sessionStatus = document.querySelector("#sessionStatus");

function displaySavedValues() {
  localInput.value = localStorage.getItem("backend-local-note") || "";
  sessionInput.value = sessionStorage.getItem("backend-session-note") || "";
  localStatus.textContent = localInput.value ? "A local note is saved." : "No local note saved.";
  sessionStatus.textContent = sessionInput.value ? "A session note is saved." : "No session note saved.";
}

document.querySelector("#saveLocal").addEventListener("click", () => {
  localStorage.setItem("backend-local-note", localInput.value);
  localStatus.textContent = "Saved in localStorage.";
});

document.querySelector("#clearLocal").addEventListener("click", () => {
  localStorage.removeItem("backend-local-note");
  localInput.value = "";
  localStatus.textContent = "Local note cleared.";
});

document.querySelector("#saveSession").addEventListener("click", () => {
  sessionStorage.setItem("backend-session-note", sessionInput.value);
  sessionStatus.textContent = "Saved in sessionStorage for this tab.";
});

document.querySelector("#clearSession").addEventListener("click", () => {
  sessionStorage.removeItem("backend-session-note");
  sessionInput.value = "";
  sessionStatus.textContent = "Session note cleared.";
});

displaySavedValues();
