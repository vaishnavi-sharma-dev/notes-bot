"""Tests for reading the notes and answering from them."""

import io

import pytest

from notes_bot import ask, build_store, read_pages

SAMPLE = "sample_notes/dbms_basics.pdf"


@pytest.fixture
def store():
    return build_store(read_pages(SAMPLE))


def test_sample_notes_have_four_pages():
    assert [page.metadata["page"] for page in read_pages(SAMPLE)] == [1, 2, 3, 4]


def test_blank_pages_are_skipped_but_page_numbers_stay_right(make_pdf):
    pages = read_pages(io.BytesIO(make_pdf(1, None, 3)))
    assert [page.metadata["page"] for page in pages] == [1, 3]


def test_a_scan_has_nothing_to_read(make_pdf):
    assert read_pages(io.BytesIO(make_pdf(None))) == []


@pytest.mark.parametrize(
    "question, page",
    [
        ("What is a foreign key?", 1),
        ("What is second normal form?", 2),
        ("What does ACID mean?", 3),
        ("Why do indexes make writes slower?", 4),
    ],
)
def test_the_closest_page_comes_first(gemini, store, question, page):
    ask(store, question)
    notes = gemini.prompts[-1].split("Notes:\n")[1]
    assert notes.startswith(f"Page {page}:")


def test_a_follow_up_brings_back_the_earlier_page(gemini, store):
    earlier = [
        {"role": "user", "text": "What does ACID mean?"},
        {"role": "assistant", "text": "It is what a transaction guarantees. (Page 3)"},
    ]
    ask(store, "Explain that more simply")
    assert "Page 3:" not in gemini.prompts[-1]

    ask(store, "Explain that more simply", earlier)
    assert "Page 3:" in gemini.prompts[-1]
    assert "user: What does ACID mean?" in gemini.prompts[-1]


def test_a_page_is_never_sent_twice(gemini, store):
    earlier = [{"role": "user", "text": "What is a foreign key?"}]
    ask(store, "What is a foreign key used for?", earlier)
    assert gemini.prompts[-1].count("Page 1:") == 1
