import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    groq_api_key="Your_Groq_Key",
    model_name="llama-3.1-8b-instant"
)

response = llm.invoke("What is the capital of France?")
print(response.content)
