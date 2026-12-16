import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from projects.cinesage.movie_model import Movie


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

model = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=api_key,
    temperature=0,
    max_tokens=2048,
)

parser = PydanticOutputParser(pydantic_object=Movie)

prompts = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an intelligent information extraction assistant. "
        "Carefully analyze the given paragraph and extract the requested movie information.\n"
        "{format_instructions}"
    ),
    (
        "human",
        "Extract useful information from the following paragraph:\n\n{text}"
    )
]).partial(format_instructions=parser.get_format_instructions())

# Attach parser to get a real Movie object back
chain = prompts | model | parser

paragraph = input("Enter paragraph form here: ")

# response is now an instance of Movie
response = chain.invoke({"text": paragraph})

print(response)
print(type(response))  # <class 'projects.cinesage.movie_model.Movie'>
