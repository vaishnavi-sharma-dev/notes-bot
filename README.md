# Notes Bot

Upload your class notes as a PDF and ask questions about them. Every answer comes from the
notes and shows its page number. If something isn't in the notes, the bot says so.

**Made with:** Python, LangChain, Gemini and Streamlit

## How it works

1. **Read:** take the text out of each page of the PDF.
2. **Search:** find the 2 pages closest in meaning to the question.
3. **Answer:** give those pages to Gemini and ask it to answer only from them.

This method is called RAG (Retrieval-Augmented Generation): search first, then answer.

## Start the app

1. Install [Python](https://www.python.org/downloads/) 3.12 or newer. On Windows, tick
   **Add Python to PATH** during setup.
2. Get a free key from [Google AI Studio](https://aistudio.google.com/apikey).
3. **Windows:** double-click `start.bat`. **Mac or Linux:** run `./start.sh`.
4. Paste your key when asked. The app opens in your browser.

No PDF ready? Tick "Use the sample notes" and ask "What is a foreign key?"

## Files

| File | What it does |
|---|---|
| `app.py` | The web page: upload and chat |
| `notes_bot.py` | Reads the PDF, finds the right pages, gets the answer |
| `sample_notes/` | A small PDF to try |

## Limits

- It can't read scanned PDFs, because they are pictures of text.
- It forgets the notes when you close the app.
- Gemini can make mistakes, so use the page number to check.
