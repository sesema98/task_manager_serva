const container = document.getElementById("taskContainer");

async function loadTasks() {
  const res = await fetch("/api/tasks/");
  const tasks = await res.json();

  container.innerHTML = tasks.map(t => `
    <div class="task-card ${t.priority}">
      <h3>${t.title}</h3>
      <p>${t.description || ""}</p>
      <span class="badge">${t.priority}</span>
      <span class="badge">${t.status}</span>
    </div>
  `).join("");
}

loadTasks();

