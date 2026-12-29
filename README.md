# Notes Bot

Ask questions about your class notes. Upload a PDF, type a question, and get an answer from your
own notes with the page number, so you can check it.

**Made with:** Python, LangChain, Gemini and Streamlit

## What it does

- **Answers from your notes.** Gemini is told to use only the pages the bot found.
- **Shows the page.** Answers end with the page they came from, like (Page 3).
- **Doesn't bluff.** If the answer isn't in the notes, the bot is told to say so instead of guessing.

## Start the app

1. Install [Python](https://www.python.org/downloads/) 3.12 or newer. On Windows, tick the box
   that adds Python to PATH.
2. Get a free Gemini key from [Google AI Studio](https://aistudio.google.com/apikey).
3. On this page, click **Code**, then **Download ZIP**, and unzip it.
4. Start it:
   - **Windows:** double-click `start.bat`. When Notepad opens, paste your key right after
     `GOOGLE_API_KEY=`, save, and close Notepad.
   - **Mac or Linux:** open a terminal in the project folder, run `bash start.sh`, and paste
     your key when asked.

The first start takes a few minutes because it installs what the app needs. The app then opens
in your browser.

Next time, only step 4 is needed, and your key is already saved.

## Try the sample notes

No PDF ready? Tick **Use the sample notes**. They cover database basics, and this table lets you
check the bot's answers:

| Ask this | Where the answer is |
|---|---|
| What is a foreign key? | Page 1 |
| What is second normal form? | Page 2 |
| What does ACID mean? | Page 3 |
| Why do indexes make writes slower? | Page 4 |
| Who invented the telephone? | Not in the notes, and the bot should say so |

## How it works

```mermaid
flowchart LR
    A[Your PDF] --> B[Read each page]
    B --> C[Find the closest pages]
    Q[Your question] --> C
    C --> D[Gemini reads those pages]
    D --> E[Answer with page number]
```

1. **Read:** take the text out of each page of the PDF.
2. **Search:** turn each page into an embedding, a list of numbers that stands for its meaning,
   and pick the 2 pages closest to the question. For a follow-up, also pick the pages that fit
   your recent questions.
3. **Answer:** give Gemini those pages, the recent chat and the question.

This method is called RAG (Retrieval-Augmented Generation): search first, then answer.

## If something goes wrong

| You see | Do this |
|---|---|
| The Gemini key is missing | Open the `.env` file, paste your key after `GOOGLE_API_KEY=`, save, and start the app again. |
| No text found | The PDF is a scan, which is a picture of text. Use a PDF whose text you can select. |
| Could not read the notes | Check that the PDF has no password and that your key is correct. |
| Gemini couldn't answer just now | Wait a minute and try again. Free keys limit how often you can ask. |
| Python was not found | Install Python, tick the box that adds it to PATH, and start the app again. |

## Good to know

- **It remembers the last 3 questions.** So you can ask "Explain that more simply". For anything
  older, name the topic again.
- **Notes aren't kept.** Closing or refreshing the page clears them, so upload the PDF again.
- **Only you can open it.** The app runs on your computer, and others on the same Wi-Fi can't
  reach it.
- **Your notes go to Google.** Gemini needs their text to find and write answers. With a free
  key, Google may use that text to improve its products, so don't upload anything private.
- **Gemini can make mistakes.** Use the page number to check.

## Files

| File | What it does |
|---|---|
| `app.py` | The web page: upload, chat and error messages |
| `notes_bot.py` | Reads the PDF, finds the right pages, gets the answer |
| `start.bat`, `start.sh` | Set everything up and start the app |
| `sample_notes/` | A small PDF to try |
| `tests/` | Checks that the app still works after a change |

## Run the tests

The tests use a stand-in for Gemini, so they need no key. Start the app once first, so that
everything is installed. Then run this in the project folder:

```
.venv\Scripts\python -m pip install pytest
.venv\Scripts\python -m pytest
```

On Mac or Linux, write `.venv/bin/python` instead.
