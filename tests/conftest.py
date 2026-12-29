"""Stand-ins for Gemini, so the tests need no key and no internet."""

import io
import re
import zlib
from pathlib import Path

import pytest
from langchain_core.embeddings import Embeddings
from langchain_core.messages import AIMessage
from pypdf import PdfReader, PdfWriter

import notes_bot


class FakeGemini:
    """Keeps every prompt, counts how often notes are read, and can pretend to be down."""

    prompts = []
    reads = 0
    down = False

    def __init__(self, **settings):
        pass

    def invoke(self, prompt):
        if FakeGemini.down:
            raise RuntimeError("quota exceeded")
        FakeGemini.prompts.append(prompt)
        return AIMessage("fake answer")


class FakeEmbeddings(Embeddings):
    """Counts words, so texts that share words end up close to each other."""

    def __init__(self, **settings):
        pass

    def embed_query(self, text):
        numbers = [0.01] * 2000
        for word in re.findall(r"\w{3,}", text.lower()):
            numbers[zlib.crc32(word.encode()) % 2000] += 1
        return numbers

    def embed_documents(self, texts):
        FakeGemini.reads += 1
        return [self.embed_query(text) for text in texts]


@pytest.fixture(autouse=True)
def gemini(monkeypatch):
    """Use the stand-ins in every test, and start each test fresh."""
    FakeGemini.prompts, FakeGemini.reads, FakeGemini.down = [], 0, False
    monkeypatch.setattr(notes_bot, "ChatGoogleGenerativeAI", FakeGemini)
    monkeypatch.setattr(notes_bot, "GoogleGenerativeAIEmbeddings", FakeEmbeddings)
    monkeypatch.setenv("GOOGLE_API_KEY", "fake")
    monkeypatch.chdir(Path(__file__).parent.parent)
    return FakeGemini


@pytest.fixture
def make_pdf():
    """Build a PDF from pages of the sample notes. None adds a blank page."""

    def make(*numbers):
        sample, pdf, file = PdfReader("sample_notes/dbms_basics.pdf"), PdfWriter(), io.BytesIO()
        for number in numbers:
            if number is None:
                pdf.add_blank_page(300, 300)
            else:
                pdf.add_page(sample.pages[number - 1])
        pdf.write(file)
        return file.getvalue()

    return make
