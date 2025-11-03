from fastapi import FastAPI
from mcp.api.endpoints.tasks import router as tasks_router

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "MCP Server is running"}

app.include_router(tasks_router)
