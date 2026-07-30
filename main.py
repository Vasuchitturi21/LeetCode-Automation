from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path
from leetcode_client import get_problem_details
from llm_client import generate_solution
import uvicorn

app = FastAPI(title="LeetCode Automation Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateRequest(BaseModel):
    title_slug: str
    lang: str = "python3"

@app.get("/", response_class=FileResponse)
def read_root():
    index_path = Path(__file__).parent / "index.html"
    return index_path

@app.get("/api/problem/{title_slug}")
def fetch_problem(title_slug: str):
    problem_data = get_problem_details(title_slug)
    if not problem_data:
        raise HTTPException(status_code=404, detail="Problem not found")

    return {
        "success": True,
        "problem": {
            "title": problem_data.get("title"),
            "difficulty": problem_data.get("difficulty"),
            "content": problem_data.get("content", ""),
        }
    }

@app.post("/api/generate")
def generate_code(request: GenerateRequest):
    problem_data = get_problem_details(request.title_slug)
    if not problem_data:
        raise HTTPException(status_code=404, detail="Problem not found")

    solution_code = generate_solution(
        problem_title=problem_data.get("title"),
        problem_content=problem_data.get("content", ""),
        lang=request.lang,
    )

    return {
        "success": True,
        "solution": solution_code
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
