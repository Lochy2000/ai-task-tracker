# Pydantic Task Models
from pydantic import BaseModel, Field
from typing import List, Optional

class SubTask(BaseModel):
    id: str
    text: str
    completed: bool = False

class Task(BaseModel):
    id: str
    title: str
    priority: str = Field(description="High, Medium, or Low")
    context_hint: Optional[str] = Field(description="AI-generated tip or solution")
    sub_tasks: List[SubTask]
    is_multi_day: bool = False

class ProjectState(BaseModel):
    projects: List[dict] # Nested structure for projects containing Tasks