const $ = (selector) => document.querySelector(selector);
const $$ = (selector) => [...document.querySelectorAll(selector)];

function showMessage(target, message, type = "success") {
  target.innerHTML = `<p class="${type === "error" ? "error-text" : "success-text"}">${escapeHTML(message)}</p>`;
}
function escapeHTML(value) {
  return String(value ?? "").replace(/[&<>"']/g, ch => ({
    "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#039;"
  }[ch]));
}
async function postJSON(url, payload) {
  const response = await fetch(url, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify(payload)
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || "Something went wrong.");
  return data;
}
function activateNav() {
  const links = $$(".nav-link");
  const sections = links.map(a => document.querySelector(a.getAttribute("href"))).filter(Boolean);
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        links.forEach(a => a.classList.toggle("active", a.getAttribute("href") === `#${entry.target.id}`));
      }
    });
  }, {rootMargin:"-25% 0px -65% 0px"});
  sections.forEach(section => observer.observe(section));
}
$("#menuToggle")?.addEventListener("click", () => $("#mainNav").classList.toggle("open"));
$$(".nav-link").forEach(link => link.addEventListener("click", () => $("#mainNav").classList.remove("open")));
activateNav();

$("#guidanceForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const form = new FormData(event.currentTarget);
  const target = $("#guidanceResult");
  target.innerHTML = "<p>Finding career directions…</p>";
  try {
    const data = await postJSON("/api/guidance", Object.fromEntries(form.entries()));
    target.innerHTML = `<p class="success-text">Suggested directions for ${escapeHTML(data.interest)}:</p>` +
      data.recommendations.map(item => `<div class="result-card"><b>${escapeHTML(item.name)}</b><p>${escapeHTML(item.description)}</p></div>`).join("");
  } catch (error) { showMessage(target, error.message, "error"); }
});

$("#recommendForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const skills = $$('input[name="skills"]:checked').map(input => input.value);
  const target = $("#recommendResult");
  target.innerHTML = "<p>Comparing your skills with career profiles…</p>";
  try {
    const data = await postJSON("/api/recommend", {skills});
    target.innerHTML = data.results.map(item => `
      <div class="match-card">
        <div class="match-head"><b>${escapeHTML(item.career)}</b><span class="match-score">${item.score}%</span></div>
        <div class="match-bar"><span style="width:${item.score}%"></span></div>
        <p><b>Matched:</b> ${escapeHTML(item.matched.join(", ") || "No direct matches yet")}</p>
        <p><b>To develop:</b> ${escapeHTML(item.missing.join(", ") || "No gaps in this sample profile")}</p>
      </div>`).join("");
  } catch (error) { target.innerHTML = `<p class="error-text">${escapeHTML(error.message)}</p>`; }
});

$("#roadmapButton").addEventListener("click", async () => {
  const target = $("#roadmapResult");
  target.innerHTML = "<p>Building your learning roadmap…</p>";
  try {
    const data = await postJSON("/api/roadmap", {career: $("#roadmapCareer").value});
    target.innerHTML = `<h3>${escapeHTML(data.career)}</h3>` + data.steps.map((step, index) => `
      <div class="roadmap-step"><span class="step-number">${index + 1}</span><div><b>${escapeHTML(step)}</b><p>Suggested learning milestone</p></div></div>`).join("");
  } catch (error) { target.innerHTML = `<p class="error-text">${escapeHTML(error.message)}</p>`; }
});

$("#resumeForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const target = $("#resumeResult");
  const formData = new FormData(event.currentTarget);
  target.innerHTML = "<p>Reviewing resume content…</p>";
  try {
    const response = await fetch("/api/resume", {method:"POST", body:formData});
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Could not analyze the resume.");
    target.innerHTML = `<div class="result-card"><b>Skills identified (${data.skills.length})</b><p>${data.skills.length ? data.skills.map(escapeHTML).join(" · ") : "No matching skills found in the current keyword list."}</p><p>Text length: ${data.character_count} characters</p></div>` +
      `<div class="result-card"><b>Suggestions</b><p>${data.suggestions.map(s => "• " + escapeHTML(s)).join("<br>")}</p></div>`;
  } catch (error) { showMessage(target, error.message, "error"); }
});

const rangeConfig = [
  ["attendance", "attendanceOut", "%"],
  ["assignment", "assignmentOut", "%"],
  ["internal_exam", "examOut", "%"],
  ["study_hours", "hoursOut", " hrs"]
];
rangeConfig.forEach(([inputId, outputId, suffix]) => {
  const input = document.getElementById(inputId);
  const output = document.getElementById(outputId);
  input.addEventListener("input", () => output.textContent = input.value + suffix);
});
$("#performanceForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const target = $("#performanceResult");
  const payload = Object.fromEntries(new FormData(event.currentTarget).entries());
  Object.keys(payload).forEach(key => payload[key] = Number(payload[key]));
  target.innerHTML = "<p>Preparing your student insights…</p>";
  try {
    const data = await postJSON("/api/performance", payload);
    target.innerHTML = `<div class="score-display"><div class="score-number">${data.score}%</div><p><b>${escapeHTML(data.message)}</b><br><span>${escapeHTML(data.method)}</span></p></div><p class="fine-print">${escapeHTML(data.notice)}</p>`;
  } catch (error) { showMessage(target, error.message, "error"); }
});
