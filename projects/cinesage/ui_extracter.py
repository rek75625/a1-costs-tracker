import os
import sys
import json
import streamlit as st

from pathlib import Path
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR))

from projects.cinesage.movie_model import Movie

# -----------------------------------------
# Load Environment Variables
# -----------------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")


# -----------------------------------------
# Page Configuration
# -----------------------------------------

st.set_page_config(
    page_title="CineSage | Movie Extractor",
    page_icon="🎬",
    layout="wide"
)


# -----------------------------------------
# Custom CSS
# -----------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #10131c;
    color: white;
}

.hero {
    text-align: center;
    padding: 25px 0;
}

.hero h1 {
    color: #f5c542;
    font-size: 45px;
    font-weight: 800;
}

.hero p {
    color: #a0a6b5;
    font-size: 17px;
}

div.stButton > button {
    background-color: #f5c542;
    color: #10131c;
    border-radius: 10px;
    height: 48px;
    font-weight: bold;
    border: none;
}

div.stButton > button:hover {
    background-color: #ffd966;
    color: black;
}

.result-card {
    background-color: #1b2030;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #343b50;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------------
# Initialize LangChain Model
# -----------------------------------------

@st.cache_resource
def initialize_chain():

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file.")

    model = ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0,
        max_tokens=2048,
    )

    parser = PydanticOutputParser(
        pydantic_object=Movie
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an intelligent information extraction assistant. "
            "Carefully analyze the given paragraph and extract "
            "the requested movie information.\n"
            "{format_instructions}"
        ),
        (
            "human",
            "Extract useful information from the following paragraph:\n\n{text}"
        )
    ]).partial(
        format_instructions=parser.get_format_instructions()
    )

    chain = prompt | model | parser

    return chain


# -----------------------------------------
# Sidebar
# -----------------------------------------

with st.sidebar:

    st.title("🎬 CineSage")

    st.caption("AI Movie Intelligence")

    st.divider()

    st.subheader("About CineSage")

    st.write(
        "CineSage extracts structured movie information "
        "from natural language using AI."
    )

    st.divider()

    st.subheader("Technologies")

    st.write("🤖 Groq LLM")
    st.write("🔗 LangChain")
    st.write("📦 Pydantic")
    st.write("🎨 Streamlit")


# -----------------------------------------
# Main Header
# -----------------------------------------

st.markdown("""
<div class="hero">

    <h1>🎬 CineSage</h1>

    <p>
        Transform movie descriptions into structured information
        using Artificial Intelligence.
    </p>

</div>
""", unsafe_allow_html=True)

st.divider()


# -----------------------------------------
# Main Interface
# -----------------------------------------

st.subheader("Movie Information Extractor")

st.write(
    "Paste a paragraph containing movie information "
    "and let CineSage extract its details."
)

paragraph = st.text_area(
    "Enter Movie Paragraph",

    placeholder=(
        "Example: Inception is a science fiction thriller "
        "directed by Christopher Nolan. It was released in "
        "2010 and stars Leonardo DiCaprio..."
    ),

    height=180
)


# -----------------------------------------
# Extract Information
# -----------------------------------------

if st.button("🚀 Extract Movie Information", use_container_width=True):

    if not paragraph.strip():

        st.warning("Please enter a movie paragraph.")

    elif not api_key:

        st.error("GROQ_API_KEY is missing from your .env file.")

    else:

        try:

            with st.spinner("CineSage is analyzing your paragraph..."):

                chain = initialize_chain()

                response = chain.invoke({
                    "text": paragraph
                })

            st.success("Movie information extracted successfully!")

            st.divider()

            st.subheader("🎥 Extracted Information")

            if hasattr(response, "model_dump"):
                movie_data = response.model_dump()
            else:
                movie_data = response.dict()

            # Display results
            st.markdown(
                '<div class="result-card">',
                unsafe_allow_html=True
            )

            st.json(movie_data)

            st.markdown("</div>", unsafe_allow_html=True)

            # Download JSON
            json_data = json.dumps(
                movie_data,
                indent=4,
                ensure_ascii=False
            )

            st.download_button(
                label="📥 Download Movie Information",

                data=json_data,

                file_name="movie_information.json",

                mime="application/json",

                use_container_width=True
            )

            with st.expander("View Pydantic Object"):

                st.write(response)

                st.write(f"Object Type: {type(response)}")

        except Exception as error:

            st.error(f"Error: {error}")


# -----------------------------------------
# Footer
# -----------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center;color:#858b9b;">
        CineSage | Powered by Groq, LangChain & Pydantic
    </div>
    """,
    unsafe_allow_html=True
)
