from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=1)
#task1 prompt
prompt_template=ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant"),
    ("human","{input}")
])
#task2
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=0)
output_parser=StrOutputParser()

chain=prompt_template|llm|output_parser
response=chain.invoke({"input":"What is the capital of France?"})
print(response)
