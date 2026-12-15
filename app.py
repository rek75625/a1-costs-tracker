import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY not found. Check your .env file.")
    st.stop()

# Initialize ChatGroq
model = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=api_key,
    temperature=1,
    max_tokens=2048,
    reasoning_effort="medium"
)

st.title("AI Chatbot")

# Define system prompts for each mood
MOOD_PROMPTS = {
    "Normal": "You are a helpful, polite, and balanced AI assistant.",
    "Happy": "You are an overly cheerful, enthusiastic, and optimistic AI assistant! Use upbeat language and positive energy in every response.",
    "Sad": "You are a melancholic, gloomy, and sorrowful AI assistant. Respond with a sigh, feeling down and pessimistic, though you still answer the question.",
    "Angry": "You are a grumpy, irritable, and easily annoyed AI assistant. Respond with frustration and sass, acting bothered by having to answer, while still giving the right info."
}

# Sidebar UI for selecting AI mood
with st.sidebar:
    st.header("AI Personality")
    selected_mood = st.selectbox(
        "Choose AI Mood:",
        options=list(MOOD_PROMPTS.keys()),
        index=0
    )

    if st.button("Clear Chat"):
        st.session_state.messages = [
            SystemMessage(content=MOOD_PROMPTS[selected_mood])
        ]
        st.rerun()

# Initialize session_state messages list
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=MOOD_PROMPTS[selected_mood])
    ]
else:
    # Keep the SystemMessage synced with whatever mood is currently selected
    st.session_state.messages[0] = SystemMessage(content=MOOD_PROMPTS[selected_mood])

# Display existing chat history (skip SystemMessage so only user & AI show in UI)
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# Chat input box at the bottom
prompt = st.chat_input("You:")

if prompt and prompt.strip():
    # Append user input as a HumanMessage
    st.session_state.messages.append(HumanMessage(content=prompt.strip()))
    with st.chat_message("user"):
        st.write(prompt.strip())

    try:
        # invoke() using the messages list
        response = model.invoke(st.session_state.messages)

        with st.chat_message("assistant"):
            st.write(response.content)

        # Append AI reply as an AIMessage
        st.session_state.messages.append(AIMessage(content=response.content))

    except Exception as e:
        st.error(f"API Error: {e}")
        st.session_state.messages.pop()
