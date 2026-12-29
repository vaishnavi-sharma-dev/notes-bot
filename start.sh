#!/bin/bash
cd "$(dirname "$0")" || exit 1

if [ ! -d .venv ]; then
    if ! command -v python3 >/dev/null; then
        echo "Python was not found. Install it from https://www.python.org/downloads/"
        echo "and run this again."
        exit 1
    fi
    echo "Setting up for the first time. This takes a few minutes..."
    python3 -m venv .venv
fi
.venv/bin/python -m pip install -q -r requirements.txt

if [ ! -f .env ]; then
    cp .env.example .env
    read -r -p "Paste your Gemini key: " key
    echo "GOOGLE_API_KEY=$key" > .env
fi

.venv/bin/python -m streamlit run app.py
