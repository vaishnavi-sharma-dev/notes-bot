#!/bin/bash
cd "$(dirname "$0")" || exit 1

if [ ! -d .venv ]; then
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
