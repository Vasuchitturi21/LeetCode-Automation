# LeetCode Automation Platform

This project is a simple LeetCode automation platform built with Python, FastAPI, and a generative AI solution backend.

## Features
- Fetch LeetCode problem title, difficulty, and content using the official GraphQL endpoint.
- Generate a problem solution via Google Gemini AI.
- Browser-based UI to discover problems and preview generated code.

## Setup
1. Activate the virtual environment:
   - Windows PowerShell:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - Windows Command Prompt:
     ```bat
     .\venv\Scripts\activate.bat
     ```

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. Create or update the `.env` file with your Gemini API key:
   ```ini
   GEMINI_API_KEY=your_google_gemini_api_key_here
   ```

## Run the project
```powershell
python main.py
```

Open `http://localhost:8000` in your browser.

## Notes
- The UI includes a language selector for generated code.
- If `GEMINI_API_KEY` is not configured, the generator returns a placeholder response.
- Use a valid LeetCode slug such as `two-sum`, `add-two-numbers`, or `longest-substring-without-repeating-characters`.
