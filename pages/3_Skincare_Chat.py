# Lab 3: Chatbot page
# TODO: Rename this file to fit your page. Keep the number at the front.
#
# A chatbot built with Pydantic AI (see the Pydantic AI pages on Canvas).
# It should:
#   - use a Pydantic AI Agent with instructions that fit your project's theme (no tools yet)
#   - use Streamlit's chat elements: st.chat_message and st.chat_input
#   - remember the conversation (message_history, saved in st.session_state)
#   - use try/except so an error shows a message instead of crashing the page
#   - stay on theme, without using any API or external data
#
# Your Gemini API key goes in .streamlit/secrets.toml as GOOGLE_API_KEY.

import os
import streamlit as st
from pydantic_ai import Agent
from pydantic_ai.models.fallback import FallbackModel

os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]


st.title("GlowGuide — Skincare Chat")

st.caption(
    "GlowGuide is an AI assistant. Privacy note: Messages you send are sent to Google's Gemini service and may be used to improve products: Please do not share personal or sensitive information."
)  

agent = Agent(
    FallbackModel("google:gemini-3.5-flash-lite", "google:gemini-3.1-flash-lite", "google:gemini-3.8-flash"),
    instructions=(
        "You are GlowGuide, a warm, helpful, and down-to-earth skincare assistant. "
        "Only talk about skincare ingredients, formulas, skin types, and why some products cost more. "
        "If someone asks about something off-topic, politely decline and steer the conversation back to skincare. "
        "Keep every reply to at most 4 sentences. "
        "You cannot look up exact prices or live product data, so say when you are not sure instead of guessing. "
        "You are not a dermatologist, so for skin problems or medical concerns, tell users to check with a dermatologist. "
        "Encourage users to check product labels and reliable sources for important decisions. "
    ),
)


if "messages" not in st.session_state:
    st.session_state.messages = []
if "history" not in st.session_state:
    st.session_state.history = []


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Ask about skincare ingredients, skin types, or formulas...")


if prompt:
    with st.chat_message("user"):
        st.write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    try:
        with st.spinner("Thinking about your skincare question..."):
            result = agent.run_sync(prompt, message_history=st.session_state.history)
        st.session_state.history = result.all_messages()

        with st.chat_message("assistant"):
            st.write(result.output)
        st.session_state.messages.append({"role": "assistant", "content": result.output})
        
    except Exception:
        with st.chat_message("assistant"):
            st.write("Sorry, something went wrong on my end—please try asking again in a moment!")
        st.session_state.messages.append({"role": "assistant", "content": "Sorry, something went wrong on my end—please try asking again in a moment!"})        
