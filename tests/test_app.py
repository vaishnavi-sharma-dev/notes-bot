"""Tests for the web page. They run it without a browser."""

import pytest
from streamlit.testing.v1 import AppTest


@pytest.fixture
def app():
    return AppTest.from_file("../app.py", default_timeout=30).run()


def upload(app, pdf, name="notes.pdf"):
    app.file_uploader[0].upload(name, pdf, "application/pdf").run()


def say(app, question):
    app.chat_input[0].set_value(question).run()


def chat(app):
    return [message.markdown[0].value for message in app.chat_message]


def test_a_missing_key_is_explained(app, monkeypatch):
    monkeypatch.delenv("GOOGLE_API_KEY")
    app.run()
    assert "key is missing" in app.error[0].value


def test_chat_with_the_sample_notes(app, gemini):
    app.checkbox[0].check().run()
    say(app, "What is a foreign key?")
    say(app, "Explain that more simply")
    assert chat(app) == [
        "What is a foreign key?",
        "fake answer",
        "Explain that more simply",
        "fake answer",
    ]
    assert gemini.reads == 1  # the notes are read once, not once per question
    assert "user: What is a foreign key?" in gemini.prompts[-1]


def test_gemini_being_down_does_not_crash_the_chat(app, gemini):
    app.checkbox[0].check().run()
    gemini.down = True
    say(app, "What is a foreign key?")
    assert not app.exception
    assert "couldn't answer" in chat(app)[-1]


def test_a_scan_is_explained(app, make_pdf):
    upload(app, make_pdf(None))
    assert "looks like a scan" in app.error[0].value


def test_a_broken_pdf_is_explained(app):
    upload(app, b"this is not a PDF")
    assert "Could not read the notes" in app.error[0].value


def test_new_notes_start_a_new_chat(app, make_pdf):
    upload(app, make_pdf(1), "first.pdf")
    say(app, "What is a foreign key?")
    assert len(chat(app)) == 2
    upload(app, make_pdf(2), "second.pdf")
    assert chat(app) == []
