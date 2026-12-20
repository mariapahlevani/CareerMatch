const fileInput = document.getElementById("resume-file");
const dropZone = document.getElementById("drop-zone");
const uploadTitle = document.getElementById("upload-title");
const uploadSubtitle = document.getElementById("upload-subtitle");
const jobInput = document.getElementById("job-description");
const charCount = document.getElementById("char-count");
const analyzeButton = document.getElementById("analyze-button");
const errorBox = document.getElementById("error-message");
const loading = document.getElementById("loading");
const results = document.getElementById("results");

let selectedFile = null;

function updateButton() {
  analyzeButton.disabled = !(selectedFile && jobInput.value.trim().length >= 40);
}
function setFile(file) {
  if (!file) return;
  if (file.type !== "application/pdf" && !file.name.toLowerCase().endsWith(".pdf")) {
    showError("Please choose a PDF file.");
    return;
  }
  if (file.size > 5 * 1024 * 1024) {
    showError("The selected file is larger than 5 MB.");
    return;
  }
  selectedFile = file;
  uploadTitle.textContent = file.name;
  uploadSubtitle.textContent = `${(file.size / 1024 / 1024).toFixed(2)} MB · Ready to analyze`;
  clearError();
  updateButton();
}
function showError(message) {
  errorBox.textContent = message;
  errorBox.hidden = false;
}
function clearError() {
  errorBox.hidden = true;
  errorBox.textContent = "";
}
fileInput.addEventListener("change", () => setFile(fileInput.files[0]));
jobInput.addEventListener("input", () => {
  charCount.textContent = `${jobInput.value.length} characters`;
  updateButton();
});
["dragenter", "dragover"].forEach(eventName => dropZone.addEventListener(eventName, event => {
  event.preventDefault(); dropZone.classList.add("dragover");
}));
["dragleave", "drop"].forEach(eventName => dropZone.addEventListener(eventName, event => {
  event.preventDefault(); dropZone.classList.remove("dragover");
}));
dropZone.addEventListener("drop", event => setFile(event.dataTransfer.files[0]));

function renderChips(containerId, values, type, emptyText) {
  const container = document.getElementById(containerId);
  container.replaceChildren();
  if (!values.length) {
    const empty = document.createElement("span");
    empty.className = "empty-state";
    empty.textContent = emptyText;
    container.appendChild(empty);
    return;
  }
  values.forEach(value => {
    const chip = document.createElement("span");
    chip.className = `skill-chip ${type}`;
    chip.textContent = value;
    container.appendChild(chip);
  });
}
function renderRecommendations(items) {
  const container = document.getElementById("recommendations");
  container.replaceChildren();
  items.forEach(item => {
    const row = document.createElement("div");
    row.className = "recommendation";
    const icon = document.createElement("span");
    icon.className = "recommendation-icon";
    icon.textContent = "✧";
    const text = document.createElement("span");
    text.textContent = item;
    row.append(icon, text);
    container.appendChild(row);
  });
}
function renderResults(data) {
  const score = data.match_score;
  document.getElementById("match-score").textContent = `${score}%`;
  document.getElementById("score-ring").style.background =
    `conic-gradient(var(--purple) ${score * 3.6}deg, #eeeefa 0deg)`;
  document.getElementById("text-similarity").innerHTML = `${data.text_similarity}<span>%</span>`;
  document.getElementById("skill-coverage").innerHTML = `${data.skill_coverage}<span>%</span>`;
  document.getElementById("text-bar").style.width = `${data.text_similarity}%`;
  document.getElementById("skill-bar").style.width = `${data.skill_coverage}%`;
  document.getElementById("matched-count").textContent = data.matched_skills.length;
  document.getElementById("required-count").textContent = data.job_skill_count;
  document.getElementById("matched-total").textContent = data.matched_skills.length;
  document.getElementById("missing-total").textContent = data.missing_skills.length;
  document.getElementById("additional-total").textContent = data.additional_skills.length;
  document.getElementById("result-filename").textContent = `Resume: ${data.filename}`;
  document.getElementById("score-title").textContent =
    score >= 70 ? "Strong keyword alignment" : score >= 40 ? "Some relevant overlap" : "Room to improve alignment";
  document.getElementById("score-description").textContent =
    "Use this score as a starting point, then review the skill breakdown below.";
  renderChips("matched-skills", data.matched_skills, "", "No matching skills detected.");
  renderChips("missing-skills", data.missing_skills, "missing", "No missing skills detected.");
  renderChips("additional-skills", data.additional_skills, "additional", "No additional skills detected.");
  renderRecommendations(data.recommendations);
  document.getElementById("disclaimer").textContent = data.disclaimer;
  results.hidden = false;
  results.scrollIntoView({ behavior: "smooth", block: "start" });
}

analyzeButton.addEventListener("click", async () => {
  if (!selectedFile) return;
  clearError();
  loading.hidden = false;
  analyzeButton.disabled = true;
  results.hidden = true;
  const formData = new FormData();
  formData.append("resume", selectedFile);
  formData.append("job_description", jobInput.value);
  try {
    const response = await fetch("/api/analyze", { method: "POST", body: formData });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong. Please try again.");
    renderResults(data);
  } catch (error) {
    showError(error.message || "Unable to connect to the analysis server.");
  } finally {
    loading.hidden = true;
    updateButton();
  }
});

document.getElementById("reset-button").addEventListener("click", () => {
  selectedFile = null;
  fileInput.value = "";
  jobInput.value = "";
  uploadTitle.textContent = "Drop your resume here";
  uploadSubtitle.innerHTML = 'or <u>browse files</u> from your device';
  charCount.textContent = "0 characters";
  results.hidden = true;
  clearError();
  updateButton();
  window.scrollTo({ top: 0, behavior: "smooth" });
});
