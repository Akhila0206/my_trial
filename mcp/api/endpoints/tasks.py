from typing import List
from fastapi import APIRouter
from mcp.models.task import Task
from mcp.services.ado import get_ado_tasks, get_ado_task
from mcp.core.logic import determine_next_step

router = APIRouter()


@router.get("/tasks", response_model=List[Task])
async def list_tasks():
    """
    Fetches all tasks from Azure DevOps.
    """
    tasks = await get_ado_tasks()
    return tasks


@router.get("/tasks/{task_id}")
async def get_task_and_determine_action(task_id: int):
    """
    Fetches a specific task from Azure DevOps and determines the next step.
    """
    task = await get_ado_task(task_id)
    next_step_message = determine_next_step(task)

    return {
        "task": task,
        "next_action": next_step_message
    }
