# Gemini API Logic
import os
from google import genai
from google.genai import types
from schemas import ProjectState
from dotenv import load_dotenv


# Load variables from .env into the system environment
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

async def process_voice_input(voice_text: str, current_state: dict):
    sys_instruction = """
    You are a Task Architect. Update the 'Current State' based on the 'New Input'.
    1. If a task is mentioned as done, mark it completed.
    2. Use Google Search grounding to provide 'context_hints' for technical tasks.
    3. Maintain a 3-level hierarchy (Project > Task > Sub-task).
    """
    
    # Grounding tool for real-time hints
    search_tool = types.Tool(google_search=types.GoogleSearch())

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"Current State: {current_state}\nNew Input: {voice_text}",
        config=types.GenerateContentConfig(
            system_instruction=sys_instruction,
            tools=[search_tool],
            response_mime_type="application/json",
            response_schema=ProjectState
        )
    )
    return response.parsed # This returns a Pydantic object automatically