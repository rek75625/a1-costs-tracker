import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# Initialize ChatGroq instead of the raw Groq client
model = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=api_key,
    temperature=1,
    max_tokens=2048,
    reasoning_effort="medium"
)

# Use LangChain message objects in the list
messages = [
    SystemMessage(content="You are a helpful AI assistant.")
]

print("Welcome! Type 0 to exit.")

while True:
    prompt = input("You: ").strip()

    if prompt == "0":
        break

    if not prompt:
        continue

    # Append user input as a HumanMessage
    messages.append(HumanMessage(content=prompt))

    try:
        # invoke() returns an AIMessage object directly
        response = model.invoke(messages)

        print(f"AI: {response.content}\n")
        
        # Append the AI's reply (you can also do messages.append(response))
        messages.append(AIMessage(content=response.content))

    except Exception as e:
        print(f"API Error: {e}\n")
        messages.pop()
