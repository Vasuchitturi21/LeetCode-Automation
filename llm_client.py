import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

def generate_solution(problem_title: str, problem_content: str, lang: str = "python3") -> str:
    """
    Calls Google Gemini to generate a solution for the given LeetCode problem.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_google_gemini_api_key_here":
        return "# [MOCK] Solution generation skipped because actual GEMINI_API_KEY is not set.\n# Please provide the real API key in the .env file.\n\nclass Solution:\n    def __init__(self):\n        pass"
    
    try:
        client = genai.Client(api_key=api_key)
        
        prompt = f"""
You are an expert LeetCode solver. 
Please provide the optimal solution for the following LeetCode problem in {lang}.
Only provide the code, no explanations. 
Assume standard imports are available. Let the code be clean and well-documented.

Problem Title: {problem_title}
Problem Constraints and Description (HTML format):
{problem_content}
"""
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        # Strip markdown code blocks if the LLM wraps it
        result = response.text
        if result.startswith("```"):
            lines = result.split("\n")
            if len(lines) > 2:
                result = "\n".join(lines[1:-1])
        return result
    except Exception as e:
        return f"# Error generating solution: {str(e)}"
