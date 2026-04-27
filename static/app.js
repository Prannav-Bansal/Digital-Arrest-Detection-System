const message = document.querySelector("#message");
const checkButton = document.querySelector("#checkButton");
const clearButton = document.querySelector("#clearButton");
const score = document.querySelector("#score");
const label = document.querySelector("#label");
const alertText = document.querySelector("#alert");
const meterFill = document.querySelector("#meterFill");
const terms = document.querySelector("#terms");
const probabilities = document.querySelector("#probabilities");
const resultPanel = document.querySelector(".result-panel");

function setRiskClass(value) {
  resultPanel.classList.remove("risk-low", "risk-medium", "risk-high");
  if (value >= 71) resultPanel.classList.add("risk-high");
  else if (value >= 31) resultPanel.classList.add("risk-medium");
  else resultPanel.classList.add("risk-low");
  resultPanel.style.setProperty("--angle", `${value * 3.6}deg`);
}

function renderTerms(items) {
  terms.innerHTML = "";
  if (!items.length) {
    terms.innerHTML = '<span class="chip">No major risk words found</span>';
    return;
  }
  for (const item of items) {
    const chip = document.createElement("span");
    chip.className = "chip";
    chip.textContent = item;
    terms.appendChild(chip);
  }
}

function renderProbabilities(items) {
  probabilities.innerHTML = "";
  for (const [name, value] of Object.entries(items)) {
    const pill = document.createElement("span");
    pill.className = "probability";
    pill.textContent = `${name}: ${Math.round(value * 100)}%`;
    probabilities.appendChild(pill);
  }
}

async function checkMessage() {
  const text = message.value.trim();
  if (!text) {
    message.focus();
    return;
  }

  checkButton.disabled = true;
  checkButton.textContent = "Checking...";
  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || "Unable to check message");
    }
    const data = await response.json();
    score.textContent = data.risk_score;
    label.textContent = `${data.risk_level} - ${data.label}`;
    alertText.textContent = data.alert;
    meterFill.style.width = `${data.risk_score}%`;
    setRiskClass(data.risk_score);
    renderTerms(data.highlighted_terms);
    renderProbabilities(data.probabilities);
  } catch (error) {
    label.textContent = "Could not analyze";
    alertText.textContent = error.message;
  } finally {
    checkButton.disabled = false;
    checkButton.textContent = "Check Message";
  }
}

checkButton.addEventListener("click", checkMessage);
clearButton.addEventListener("click", () => {
  message.value = "";
  score.textContent = "--";
  label.textContent = "Waiting for input";
  alertText.textContent = "Paste a message and run the checker.";
  meterFill.style.width = "0%";
  terms.innerHTML = "";
  probabilities.innerHTML = "";
  resultPanel.classList.remove("risk-low", "risk-medium", "risk-high");
});

setRiskClass(0);

