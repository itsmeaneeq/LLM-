from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableLambda
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=1)
prompt_template=ChatPromptTemplate.from_messages([
    ("system","You are a movie summarizer"),
    ("human","Summarize the movie in brief{input}")
])

llm=ChatGroq(model="llama-3.1-8b-instant",temperature=1)

str_parser=StrOutputParser()

def dictionary_maker(text:str)->dict:
    return {"text":text}