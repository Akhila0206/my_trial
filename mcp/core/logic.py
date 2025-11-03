from mcp.models.task import Task


def determine_next_step(task: Task) -> str:
    """
    Determines the next action based on the task's status.
    """
    status = task.status.lower()
    if status == "to do":
        return "Task is ready to be started. Analyzing requirements with GenAI MCP."
    elif status == "in progress":
        return "Task is in progress. Awaiting completion before triggering QE360."
    elif status == "done":
        return "Task is complete. Triggering QE360 for verification."
    elif status == "closed":
        return "Task is closed. No further action needed."
    else:
        return f"Task status '{task.status}' is unrecognized. Manual review required."
