"""The brain of the app: read the notes, find the right pages, answer from them."""

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from pypdf import PdfReader

load_dotenv()  # reads the Gemini key from the .env file


def read_pages(pdf_file):
    """Take the text out of each page and remember the page number."""
    pages = []
    for number, page in enumerate(PdfReader(pdf_file).pages, start=1):
        text = page.extract_text()
        if text.strip():  # skip empty pages
            pages.append(Document(page_content=text, metadata={"page": number}))
    return pages


def build_store(pages):
    """Turn each page into an embedding (numbers that stand for its meaning)."""
    store = InMemoryVectorStore(GoogleGenerativeAIEmbeddings(model="gemini-embedding-001"))
    store.add_documents(pages)
    return store


def ask(store, question, earlier=()):
    """Find the closest pages, then let Gemini answer using only those pages.

    earlier is the recent chat, so follow-ups like "explain that more simply" work.
    """
    pages = store.similarity_search(question, k=2)

    chat = ""
    if earlier:
        # A follow-up may not name its topic, so search for the recent questions too.
        recent = " ".join(message["text"] for message in earlier if message["role"] == "user")
        pages += [page for page in store.similarity_search(recent, k=2) if page not in pages]
        chat = "Earlier chat (use it only to understand the question):\n"
        for message in earlier:
            chat += f"{message['role']}: {message['text']}\n"

    notes = ""
    for page in pages:
        notes += f"Page {page.metadata['page']}:\n{page.page_content}\n\n"

    prompt = f"""Answer the question using only the notes below.
End your answer with the page it came from, like this: (Page 3)
If the answer is not in the notes, reply only: This is not in the notes.

Notes:
{notes}
{chat}
Question: {question}"""

    gemini = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
    return gemini.invoke(prompt).text
