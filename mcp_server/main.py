from fastapi import FastAPI
from tools import get_user_progress, search_course_content
from pydantic import BaseModel
import vector_store

app = FastAPI()

# Load vector DB
vector_store.load_documents()

# -------- Tool Schemas --------

class ProgressInput(BaseModel):
    user_id: str
    course_id: str

class SearchInput(BaseModel):
    query: str

# -------- Tool Discovery --------

@app.get("/tools")
def list_tools():
    return {
        "tools": [
            {
                "name": "get_user_progress",
                "description": "Get user progress",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string"},
                        "course_id": {"type": "string"}
                    },
                    "required": ["user_id", "course_id"]
                }
            },
            {
                "name": "search_course_content",
                "description": "Search course content",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string"}
                    },
                    "required": ["query"]
                }
            }
        ]
    }

# -------- Tool Execution --------

@app.post("/tools/{tool_name}")
def call_tool(tool_name: str, payload: dict):

    if tool_name == "get_user_progress":
        data = ProgressInput(**payload)
        return {"result": get_user_progress(data.user_id, data.course_id)}

    elif tool_name == "search_course_content":
        data = SearchInput(**payload)
        return {"result": search_course_content(data.query)}

    return {"error": "Unknown tool"}