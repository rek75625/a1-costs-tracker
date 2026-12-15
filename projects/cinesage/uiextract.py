
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# Streamlit page configuration
st.set_page_config(
    page_title="Information Extractor",
    page_icon="🔍",
    layout="centered"
)

# Application title
st.title("🔍 AI Information Extractor")
st.write(
    "Enter any paragraph below and extract useful information "
    "with an AI-generated summary."
)

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY not found. Please check your .env file.")
    st.stop()

# Initialize ChatGroq
model = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=api_key,
    temperature=0,
    max_tokens=2048,
    reasoning_effort="medium"
)

# Create prompt template
prompts = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an intelligent information extraction assistant.

        Your task is to carefully analyze the given paragraph and
        extract all useful and meaningful information.

        Instructions:

        1. Identify the main subject of the paragraph.
        2. Extract important names, people, organizations, places,
           dates, and other relevant entities.
        3. Identify the category or type of the subject.
        4. Extract important attributes and details.
        5. Identify relevant relationships between people,
           organizations, events, and other entities.
        6. Extract important facts, statistics, ratings, and figures.
        7. Identify relevant topics, themes, features, or characteristics.
        8. Do not include irrelevant or repetitive information.
        9. Do not invent information that is not present in the paragraph.
        10. If a particular detail is unavailable, simply omit it.

        Present the extracted information in a clean, readable format
        using appropriate headings and bullet points.

        Finally, provide:
        - A quick summary in 2-4 sentences.
        - Key takeaways containing the most important information.

        Adapt the headings according to the type of information.
        For example, a movie paragraph may need cast, director,
        genre, release year, storyline, and rating.

        Do not use JSON, tables, or programming code.
        """
    ),
    (
        "human",
        "Extract useful information from the following paragraph:\n\n{text}"
    )
])

# Create LangChain chain
chain = prompts | model

# Text input area
paragraph = st.text_area(
    "Enter your paragraph here:",
    height=200,
    placeholder="Paste your paragraph here..."
)

# Extract information button
if st.button("Extract Information", type="primary"):

    if not paragraph.strip():
        st.warning("Please enter a paragraph first.")

    else:
        with st.spinner("Analyzing paragraph and extracting information..."):

            try:
                response = chain.invoke({"text": paragraph})

                st.success("Information extracted successfully!")

                st.subheader("Extracted Information")

                st.markdown(response.content)

            except Exception as e:
                st.error(f"An error occurred: {e}")
