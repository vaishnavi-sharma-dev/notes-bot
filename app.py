"""The web page. Start it with: streamlit run app.py"""

import os

import streamlit as st

from notes_bot import ask, build_store, read_pages

st.set_page_config(page_title="Notes Bot", page_icon="📘")
st.title("Notes Bot")
st.write("Ask questions about your class notes. Every answer shows its page.")

if not os.getenv("GOOGLE_API_KEY"):
    st.error("The Gemini key is missing. Add it to the .env file, then start the app again.")
    st.stop()

# 1. Choose the notes
uploaded = st.file_uploader("Upload your notes (PDF)", type="pdf")
use_sample = st.checkbox("Use the sample notes (database basics)")

if uploaded:
    notes_file, notes_id = uploaded, uploaded.file_id
elif use_sample:
    notes_file, notes_id = "sample_notes/dbms_basics.pdf", "sample"
else:
    st.stop()

# 2. Read them once. Streamlit runs this file again on every click,
#    so the result is kept in session_state.
if st.session_state.get("notes_id") != notes_id:
    try:
        with st.spinner("Reading your notes..."):
            pages = read_pages(notes_file)
            if not pages:
                st.error("No text found. This PDF looks like a scan, so I can't read it.")
                st.stop()
            st.session_state.store = build_store(pages)
    except Exception as error:
        print("Could not read the notes:", error)
        st.error("Could not read the notes. Check the PDF and your Gemini key, then try again.")
        st.stop()
    st.session_state.notes_id = notes_id
    st.session_state.messages = []

# 3. Chat
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["text"])

question = st.chat_input("Ask something from the notes")
if question:
    st.chat_message("user").write(question)
    try:
        with st.spinner("Looking in your notes..."):
            recent = st.session_state.messages[-6:]  # the last 3 questions and answers
            answer = ask(st.session_state.store, question, recent)
    except Exception as error:
        print("Gemini error:", error)
        answer = "Gemini couldn't answer just now. Wait a minute and try again."
    st.chat_message("assistant").write(answer)
    st.session_state.messages.append({"role": "user", "text": question})
    st.session_state.messages.append({"role": "assistant", "text": answer})
