from pathlib import Path
import yaml

def load_task(task_id, root=None):
    base = Path(root) if root else Path(__file__).resolve().parents[2] / "benchmark"
    matches = list(base.rglob(f"{task_id}.yaml"))
    if not matches: raise FileNotFoundError(f"Task not found: {task_id}")
    task = yaml.safe_load(matches[0].read_text(encoding="utf-8"))
    if task.get("task_id") != task_id: raise ValueError("Task ID mismatch")
    return task
