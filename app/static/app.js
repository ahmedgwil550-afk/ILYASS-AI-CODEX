const $ = (id) => document.getElementById(id);

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);
}

async function loadFiles() {
  try {
    const response = await fetch("/api/files");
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
  try {
    const response = await fetch("/api/plan", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({task})
    });
    const data = await response.json();
    $("result").textContent = data.plan || data.error || JSON.stringify(data, null, 2);
    $("status").textContent = data.notice || "Done.";
  } catch (error) {
    $("status").textContent = "Request failed: " + error.message;
  } finally {
    $("run").disabled = false;
  }
});

loadFiles();
loadHealth();
