from mcp.server.fastmcp import FastMCP
import json
import os
import uuid

# Create the MCP server
mcp = FastMCP("Task Manager")

# Location of our local task file
# TASK_FILE = "tasks.json"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TASK_FILE = os.path.join(BASE_DIR, "tasks.json")


def load_tasks():
    """Read tasks from tasks.json."""

    if not os.path.exists(TASK_FILE):
        return []

    with open(TASK_FILE, "r") as file:
        data = json.load(file)

    return data.get("tasks", [])


def save_tasks(tasks):
    """Save tasks to tasks.json."""

    with open(TASK_FILE, "w") as file:
        json.dump(
            {"tasks": tasks},
            file,
            indent=2
        )


@mcp.tool()
def add_task(title: str, priority: str = "medium") -> str:
    """Add a new task."""

    tasks = load_tasks()

    task = {
        "id": str(uuid.uuid4())[:8],
        "title": title,
        "priority": priority,
        "completed": False
    }

    tasks.append(task)

    save_tasks(tasks)

    return f"Task added successfully: {task}"


@mcp.tool()
def list_tasks() -> str:
    """List all tasks."""

    tasks = load_tasks()

    if not tasks:
        return "There are no tasks."

    return json.dumps(tasks, indent=2)


@mcp.tool()
def complete_task(task_id: str) -> str:
    """Mark a task as completed."""

    tasks = load_tasks()

    for task in tasks:

        if task["id"] == task_id:

            task["completed"] = True

            save_tasks(tasks)

            return f"Task completed: {task['title']}"

    return f"Task {task_id} was not found."


if __name__ == "__main__":
    mcp.run()