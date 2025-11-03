import httpx

# --- Configuration ---
SERVER_URL = "http://127.0.0.1:8000"

# --- Client Functions ---
def get_all_tasks():
    """
    Fetches all tasks from the MCP server.
    """
    try:
        response = httpx.get(f"{SERVER_URL}/tasks")
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except httpx.HTTPStatusError as exc:
        print(f"Error response {exc.response.status_code} while requesting {exc.request.url!r}.")
        return None
    except httpx.RequestError as exc:
        print(f"An error occurred while requesting {exc.request.url!r}.")
        return None

def get_task_by_id(task_id: int):
    """
    Fetches a specific task by its ID from the MCP server.
    """
    try:
        response = httpx.get(f"{SERVER_URL}/tasks/{task_id}")
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as exc:
        print(f"Error response {exc.response.status_code} while requesting {exc.request.url!r}.")
        return None
    except httpx.RequestError as exc:
        print(f"An error occurred while requesting {exc.request.url!r}.")
        return None

# --- Main Block ---
if __name__ == "__main__":
    print("--- Fetching all tasks ---")
    tasks = get_all_tasks()
    if tasks:
        for task in tasks:
            print(task)

    print("\n--- Fetching task with ID 2 ---")
    task = get_task_by_id(2)
    if task:
        print(task)

    print("\n--- Fetching task with ID 99 (not found) ---")
    task = get_task_by_id(99)
    if not task:
        print("Task not found, as expected.")
