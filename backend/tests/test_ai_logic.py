import pytest
from services import process_voice_input

@pytest.mark.asyncio
async def test_task_creation():
    # Arrange
    voice_input = "I need to fix the sink and buy some milk."
    empty_state = {"projects": []}

    # Act
    result = await process_voice_input(voice_input, empty_state)

    # Assert
    assert len(result.projects) > 0
    # Check if AI identified 'fix the sink'
    titles = [p['project_name'].lower() for p in result.projects]
    assert any("sink" in t or "house" in t for t in titles)

@pytest.mark.asyncio
async def test_task_completion():
    # Arrange
    voice_input = "I finished the sink!"
    existing_state = {"projects": [{"project_name": "Home", "tasks": [{"title": "Fix sink", "sub_tasks": []}]}]}

    # Act
    result = await process_voice_input(voice_input, existing_state)

    # Assert
    # The AI should logically mark the sink task as completed
    # (Assuming your schema/logic handles completion status)
    pass