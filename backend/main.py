# FastAPI Entry Point

from fastapi import FastAPI
from services import process_voice_input
from schemas import ProjectState

app = FastAPI(title="AI Task Tracker")

# In a real app, 'current_state' would come from a database like Supabase
mock_db = {"projects": []}

@app.post("/update-tasks")
async def update_tasks(voice_dump: str):
    updated_state = await process_voice_input(voice_dump, mock_db)
    mock_db["projects"] = updated_state.projects
    return updated_state