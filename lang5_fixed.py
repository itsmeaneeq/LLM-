from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(model="llama-3.1-8b-instant", temperature=1)
user_input = input("enter a topic:")
user_tone = input("enter a tone:")
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {tone} person"),
    ("user", "give a fun fact about {topic}")
])
prompt_given = prompt_template.invoke({"topic": user_input, "tone": user_tone})
response = llm.invoke(prompt_given)
print(response.content)
