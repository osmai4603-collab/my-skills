const taskList = document.getElementById("task-list");
const taskForm = document.getElementById("task-form");
const titleInput = document.getElementById("title-input");
const tokenInput = document.getElementById("token-input");
const refreshBtn = document.getElementById("refresh-btn");
const statusBanner = document.getElementById("status-banner");

function showBanner(msg, type = "ok") {
  statusBanner.textContent = msg;
  statusBanner.className = `banner ${type}`;
}

function authHeaders() {
  return {
    "Content-Type": "application/json",
    "Authorization": `Bearer ${tokenInput.value.trim()}`
  };
}

async function loadTasks() {
  showBanner("جاري التحميل...", "ok");
  try {
    const res = await fetch("/api/v1/tasks", { headers: authHeaders() });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    renderTasks(data.tasks || []);
    statusBanner.className = "banner hidden";
  } catch (err) {
    showBanner(`تعذر تحميل المهام: ${err.message}`, "error");
  }
}

function renderTasks(tasks) {
  taskList.replaceChildren();
  if (tasks.length === 0) {
    const empty = document.createElement("li");
    empty.className = "task-item";
    empty.textContent = "لا توجد مهام حاليًا.";
    taskList.appendChild(empty);
    return;
  }
  for (const t of tasks) {
    const li = document.createElement("li");
    li.className = "task-item";
    const span = document.createElement("span");
    span.textContent = t.title;
    const controls = document.createElement("div");
    const select = document.createElement("select");
    select.setAttribute("aria-label", `حالة ${t.title}`);
    for (const s of ["todo", "in_progress", "done"]) {
      const opt = document.createElement("option");
      opt.value = s;
      opt.textContent = s;
      opt.selected = t.status === s;
      select.appendChild(opt);
    }
    select.addEventListener("change", () => updateStatus(t.id, select.value));
    const del = document.createElement("button");
    del.type = "button";
    del.className = "delete-btn";
    del.textContent = "حذف";
    del.addEventListener("click", () => deleteTask(t.id));
    controls.append(select, del);
    li.append(span, controls);
    taskList.appendChild(li);
  }
}

async function updateStatus(id, status) {
  const res = await fetch(`/api/v1/tasks/${id}`, {
    method: "PATCH", headers: authHeaders(), body: JSON.stringify({ status })
  });
  if (!res.ok) return showBanner(`فشل التحديث: ${res.status}`, "error");
  loadTasks();
}

async function deleteTask(id) {
  const res = await fetch(`/api/v1/tasks/${id}`, { method: "DELETE", headers: authHeaders() });
  if (!res.ok) return showBanner(`فشل الحذف: ${res.status}`, "error");
  loadTasks();
}

taskForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const title = titleInput.value.trim();
  if (!title) return;
  const res = await fetch("/api/v1/tasks", {
    method: "POST", headers: authHeaders(), body: JSON.stringify({ title })
  });
  if (!res.ok) return showBanner(`فشل الإنشاء: ${res.status}`, "error");
  titleInput.value = "";
  loadTasks();
});

refreshBtn.addEventListener("click", loadTasks);
loadTasks();
