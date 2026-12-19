from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="DevOps Task Manager", version="1.0.1")

TASKS = [
    {"id": 1, "title": "Create Python project", "done": True},
    {"id": 2, "title": "Configure automatic Vercel deployment", "done": True},
    {"id": 3, "title": "Run JMeter load test", "done": False},
]

@app.get("/", response_class=HTMLResponse)
def home():
    return HTMLResponse("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>DevOps Task Manager</title>
<style>
body{font-family:Arial,sans-serif;background:#f3f6fb;margin:0;color:#172033}
main{max-width:760px;margin:55px auto;padding:28px;background:white;border-radius:16px;box-shadow:0 8px 30px #17203312}
h1{margin-top:0;color:#3157c8}.sub{color:#667085}
input{padding:12px;border:1px solid #ccd3df;border-radius:8px;width:65%;max-width:420px}
button{padding:12px 18px;border:0;border-radius:8px;background:#3157c8;color:white;cursor:pointer}
li{padding:12px;margin:9px 0;background:#f3f6fb;border-radius:8px}
small{color:#667085}
</style></head>
<body><main>
<h1>DevOps Task Manager</h1>
<p class="sub">A Python + FastAPI demo for Git push, automatic Vercel deployment and JMeter load testing.</p>
<form id="taskForm"><input id="taskTitle" placeholder="Enter a new task" required><button>Add task</button></form>
<ul id="tasks"></ul>
<small id="status">Loading tasks…</small>
</main>
<script>
async function loadTasks(){
  const response=await fetch('/api/tasks');
  const tasks=await response.json();
  document.getElementById('tasks').innerHTML=tasks.map(t=>`<li>${t.done?'✅':'⬜'} ${t.title}</li>`).join('');
  document.getElementById('status').textContent='Live API connected successfully.';
}
document.getElementById('taskForm').addEventListener('submit',async e=>{
  e.preventDefault();
  const title=document.getElementById('taskTitle').value;
  await fetch('/api/tasks',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({title})});
  document.getElementById('taskTitle').value=''; await loadTasks();
});
loadTasks();
</script></body></html>""")

@app.get("/health")
def health():
    return {"status": "ok", "service": "devops-task-manager"}

@app.get("/api/tasks")
def get_tasks():
    return TASKS

@app.post("/api/tasks")
def add_task(payload: dict):
    title = str(payload.get("title", "")).strip()
    if not title:
        return {"error": "Task title is required"}
    task = {"id": max((t["id"] for t in TASKS), default=0) + 1, "title": title, "done": False}
    TASKS.append(task)
    return task
