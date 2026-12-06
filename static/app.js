const materialText = document.getElementById("material-text");
const materialStatus = document.getElementById("material-status");
const topicsList = document.getElementById("topics-list");
const problemText = document.getElementById("problem-text");
const ocrStatus = document.getElementById("ocr-status");
const hintBox = document.getElementById("hint-box");
const hintContent = document.getElementById("hint-content");
const solutionBox = document.getElementById("solution-box");
const solutionTitle = document.getElementById("solution-title");
const solutionSteps = document.getElementById("solution-steps");
const solutionExtras = document.getElementById("solution-extras");

function setStatus(el, msg, isError) {
  el.textContent = msg;
  el.classList.toggle("error", !!isError);
}

function selectedLevel() {
  const el = document.querySelector('input[name="level"]:checked');
  return el ? el.value : "high_school";
}

async function refreshTopics() {
  try {
    const res = await fetch("/api/topics");
    const data = await res.json();
    topicsList.innerHTML = "";
    if (!data.topics.length) {
      topicsList.innerHTML = '<span class="topic-chip">אין נושאים עדיין — הדבק חומר הוראה</span>';
      return;
    }
    for (const t of data.topics) {
      const chip = document.createElement("span");
      chip.className = "topic-chip";
      chip.textContent = t.title + " (" + (t.level === "university" ? "אוניברסיטה" : "תיכון") + ")";
      topicsList.appendChild(chip);
    }
  } catch (e) {
    setStatus(materialStatus, "שגיאה בטעינת הנושאים", true);
  }
}

async function saveMaterialText() {
  const text = materialText.value.trim();
  if (!text) {
    setStatus(materialStatus, "שדה החומר ריק — הדבק חומר הוראה תחילה.", true);
    return;
  }
  setStatus(materialStatus, "שומר...");
  const body = new URLSearchParams();
  body.append("text", text);
  const res = await fetch("/api/materials", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: body.toString(),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    setStatus(materialStatus, "שגיאה: " + (err.detail || res.status), true);
    return;
  }
  const data = await res.json();
  setStatus(materialStatus, "נשמרו הנושאים: " + data.added.join(", ") + " (סה"כ: " + data.count + ")");
  refreshTopics();
}

async function uploadMaterialFile(file) {
  setStatus(materialStatus, "מעלה קובץ...");
  const fd = new FormData();
  fd.append("file", file);
  const res = await fetch("/api/materials/upload", { method: "POST", body: fd });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    setStatus(materialStatus, "שגיאה: " + (err.detail || res.status), true);
    return;
  }
  const data = await res.json();
  setStatus(materialStatus, "הועלה: " + data.added.join(", ") + " (סה"כ: " + data.count + ")");
  refreshTopics();
}

async function analyzeProblem() {
  const text = problemText.value.trim();
  if (!text) {
    setStatus(ocrStatus, "שדה הבעיה ריק.", true);
    return;
  }
  hintBox.classList.add("hidden");
  solutionBox.classList.add("hidden");
  setStatus(ocrStatus, "מנתח...");
  const res = await fetch("/api/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: text, level: selectedLevel() }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    setStatus(ocrStatus, "שגיאה: " + (err.detail || res.status), true);
    return;
  }
  const data = await res.json();
  setStatus(ocrStatus, "");
  if (!data.detected) {
    setStatus(ocrStatus, data.message, true);
    return;
  }
  hintContent.textContent = data.hint;
  hintBox.classList.remove("hidden");
  solutionBox.dataset.payload = JSON.stringify(data);
}

function showSolution() {
  const data = JSON.parse(solutionBox.dataset.payload || "{}");
  solutionTitle.textContent = "פתרון — " + (data.topic_title || "") + " (רמת " + (data.level_label || "") + ")";
  solutionSteps.innerHTML = "";
  for (const step of data.steps || []) {
    const li = document.createElement("li");
    li.textContent = step;
    solutionSteps.appendChild(li);
  }
  let extras = "";
  if (data.formulas && data.formulas.length) {
    extras += "<h4>נוסחאות</h4><ul>";
    for (const f of data.formulas) {
      extras += "<li><code>" + f.formula + "</code>" + (f.description ? " — " + f.description : "") + "</li>";
    }
    extras += "</ul>";
  }
  if (data.tips && data.tips.length) {
    extras += "<h4>טיפים</h4><ul>";
    for (const t of data.tips) extras += "<li>" + t + "</li>";
    extras += "</ul>";
  }
  solutionExtras.innerHTML = extras;
  solutionBox.classList.remove("hidden");
}

async function runOcr(file) {
  if (typeof Tesseract === "undefined") {
    setStatus(ocrStatus, "ספריית ה-OCR (Tesseract.js) לא נטענה — בדוק חיבור לאינטרנט.", true);
    return;
  }
  setStatus(ocrStatus, "מזהה טקסט מהתמונה...");
  try {
    const result = await Tesseract.recognize(file, "heb+eng", { logger: () => {} });
    problemText.value = result.data.text;
    setStatus(ocrStatus, 'הטקסט זוהה מהתמונה. לחץ על "נתח ופתור".');
  } catch (e) {
    setStatus(ocrStatus, "שגיאה ב-OCR: " + e.message, true);
  }
}

document.getElementById("btn-save-text").addEventListener("click", saveMaterialText);
document.getElementById("file-input").addEventListener("change", (e) => {
  if (e.target.files.length) uploadMaterialFile(e.target.files[0]);
});
document.getElementById("btn-analyze").addEventListener("click", analyzeProblem);
document.getElementById("btn-show-solution").addEventListener("click", showSolution);
document.getElementById("image-input").addEventListener("change", (e) => {
  if (e.target.files.length) runOcr(e.target.files[0]);
});

refreshTopics();
