from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=0)
messages=[SystemMessage(content="You are a person who is ready to love"),HumanMessage(content="How are you?"),AIMessage(content="I'm fine")]
response=llm.invoke(messages)
print(response.content)