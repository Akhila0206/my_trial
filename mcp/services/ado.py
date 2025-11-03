import httpx
from typing import List
from fastapi import HTTPException

from mcp.core.config import ADO_ORGANIZATION_URL, ADO_PROJECT, ADO_PAT
from mcp.models.task import Task


async def get_ado_client():
    """Creates and returns an httpx.AsyncClient with ADO authentication."""
    headers = {
        "Content-Type": "application/json",
    }
    auth = ("", ADO_PAT)
    return httpx.AsyncClient(headers=headers, auth=auth)


async def get_ado_tasks() -> List[Task]:
    """Fetches a list of work items from Azure DevOps."""
    wiql_query = {
        "query": f"SELECT [System.Id], [System.Title], [System.State], [System.Description] FROM WorkItems WHERE [System.TeamProject] = '{ADO_PROJECT}' AND [System.WorkItemType] = 'Task' ORDER BY [System.CreatedDate] DESC"
    }
    query_url = f"{ADO_ORGANIZATION_URL}/{ADO_PROJECT}/_apis/wit/wiql?api-version=6.0"

    async with await get_ado_client() as client:
        try:
            response = await client.post(query_url, json=wiql_query)
            response.raise_for_status()
            query_results = response.json()

            work_item_ids = [item["id"] for item in query_results.get("workItems", [])]

            if not work_item_ids:
                return []

            ids_str = ",".join(map(str, work_item_ids))
            details_url = f"{ADO_ORGANIZATION_URL}/_apis/wit/workitems?ids={ids_str}&api-version=6.0"

            details_response = await client.get(details_url)
            details_response.raise_for_status()
            work_items_data = details_response.json().get("value", [])

            tasks = [
                Task(
                    id=item["id"],
                    title=item["fields"].get("System.Title", "No Title"),
                    status=item["fields"].get("System.State", "Unknown"),
                    description=item["fields"].get("System.Description", "")
                )
                for item in work_items_data
            ]
            return tasks

        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=e.response.status_code, detail=f"Error fetching tasks from ADO: {e.response.text}")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))


async def get_ado_task(task_id: int) -> Task:
    """Fetches a single work item from Azure DevOps."""
    url = f"{ADO_ORGANIZATION_URL}/_apis/wit/workitems/{task_id}?api-version=6.0"

    async with await get_ado_client() as client:
        try:
            response = await client.get(url)
            response.raise_for_status()
            data = response.json()

            return Task(
                id=data["id"],
                title=data["fields"].get("System.Title", "No Title"),
                status=data["fields"].get("System.State", "Unknown"),
                description=data["fields"].get("System.Description", "")
            )
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise HTTPException(status_code=404, detail="Task not found in Azure DevOps")
            raise HTTPException(status_code=e.response.status_code, detail=f"Error fetching task from ADO: {e.response.text}")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
