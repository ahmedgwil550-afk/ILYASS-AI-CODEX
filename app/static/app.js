const $ = (id) => document.getElementById(id);
let lastTask = "";
let lastResponse = "";

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);
}

async function loadFiles() {
  try {
    const response = await fetch("/api/files");
    if (!response.ok) throw new Error("Files request failed");
    const data = await response.json();
    $("files").innerHTML = data.files.length
      ? data.files.map((file) => "<li>" + escapeHtml(file) + "</li>").join("")
      : "<li>Workspace is empty. Add a project to the workspace folder.</li>";
  } catch {
    $("files").textContent = "Could not load files.";
  }
}

async function loadHealth() {
  try {
    const response = await fetch("/api/health");
    const data = await response.json();
    $("mode").textContent = data.mode + " mode";
  } catch {
    $("mode").textContent = "offline";
  }
}

$("run").addEventListener("click", async () => {
  const task = $("task").value.trim();
  if (!task) {
    $("status").textContent = "Enter a task first.";
    return;
  }
  $("run").disabled = true;
  $("status").textContent = "Analyzing…";
  $("result").textContent = "";
  $("feedback").hidden = true;
  try {
    const response = await fetch("/api/plan", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({task})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Analysis failed");
    $("result").textContent = data.plan || data.error || JSON.stringify(data, null, 2);
    $("status").textContent = data.notice || "Done.";
    if (data.plan) {
      lastTask = task;
      lastResponse = data.plan;
      $("feedback").hidden = false;
      $("feedback-status").textContent = "";
    }
  } catch (error) {
    $("status").textContent = "Request failed: " + error.message;
  } finally {
    $("run").disabled = false;
  }
});

async function sendFeedback(rating) {
  $("helpful").disabled = true;
  $("improve").disabled = true;
  $("feedback-status").textContent = "Saving…";
  try {
    const response = await fetch("/api/feedback", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({task: lastTask, response: lastResponse, rating})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Could not save feedback");
    $("feedback-status").textContent = "Feedback saved. Thank you.";
  } catch (error) {
    $("feedback-status").textContent = error.message;
  } finally {
    $("helpful").disabled = false;
    $("improve").disabled = false;
  }
}

$("helpful").addEventListener("click", () => sendFeedback("helpful"));
$("improve").addEventListener("click", () => sendFeedback("needs_improvement"));
loadFiles();
loadHealth();
