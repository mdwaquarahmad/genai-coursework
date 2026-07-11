"""Streamlit UI for the Project 1 tool-calling assistant.

Run with: streamlit run app.py
The app runs before you implement the loop; it will tell you what is left to do.
"""
import streamlit as st

from agent import run_agent

st.set_page_config(page_title="Tool-Calling Assistant", page_icon="*")
st.title("Tool-Calling Assistant")
st.caption("Project 1 - Production GenAI Engineering Program")

if "history" not in st.session_state:
    st.session_state.history = []

for role, text in st.session_state.history:
    st.chat_message(role).write(text)

prompt = st.chat_input("Ask me something. I can do arithmetic and count words.")
if prompt:
    st.session_state.history.append(("user", prompt))
    st.chat_message("user").write(prompt)
    try:
        answer = run_agent(prompt)
    except NotImplementedError:
        answer = "The agent loop is not implemented yet. Open agent.py and complete run_agent()."
    st.session_state.history.append(("assistant", answer))
    st.chat_message("assistant").write(answer)
