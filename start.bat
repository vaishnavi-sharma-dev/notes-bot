@echo off
cd /d "%~dp0"

if not exist .venv (
    echo Setting up for the first time. This takes a few minutes...
    python -m venv .venv
)
.venv\Scripts\python -m pip install -q -r requirements.txt

if not exist .env (
    copy .env.example .env >nul
    echo Paste your Gemini key after GOOGLE_API_KEY= then save and close Notepad.
    notepad .env
)

.venv\Scripts\python -m streamlit run app.py
pause
