from typing import List, Optional
import re
import json
import os

def normalize_title(s: str) -> str:
    return s.strip().lower()

def find_project(projects: List[object], title: str) -> Optional[object]:
    target = normalize_title(title)
    for project in projects:
        if normalize_title(project.title) == target:
            return project
    return None

def find_user(users: List[object], email: str) -> Optional[object]:
    target = email.strip().lower()
    for user in users:
        if getattr(user, "email", "").strip().lower() == target:
            return user
    return None

def assign_task_to_project(projects: List[object], project_title: str, title: str, status: str, assigned_to: str):
    project = find_project(projects, project_title)
    if project is None:
        raise ValueError("Project not found")
    from ..main import Task
    task = Task(title, status, assigned_to)
    project.tasks.append(task)
    return task

def assign_project_to_user(users: List[object], projects: List[object], user_email: str, project_title: str) -> bool:
    user = find_user(users, user_email)
    if user is None:
        raise ValueError("User not found")
    project = find_project(projects, project_title)
    if project is None:
        raise ValueError("Project not found")
    if project not in user.projects:
        user.projects.append(project)
    if user not in project.users:
        project.users.append(user)
    return True

def is_valid_email(email: str) -> bool:
    # simple regex for basic validation
    pattern = r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email.strip()) is not None

def load_db(path: str = "data/database.json") -> Optional[dict]:
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_db(data: dict, path: str = "data/database.json") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def list_project_tasks(project) -> List[str]:
    lines = []
    for task in project.tasks:
        lines.append(f"{task.title} | {task.status} | {task.assigned_to}")
    return lines

def completed_tasks(projects: List[object]) -> List[object]:
    out = []
    for project in projects:
        for task in project.tasks:
            s = (task.status or "").strip().lower()
            if "complete" in s or s in ("done", "finished"):
                out.append((project, task))
    return out
