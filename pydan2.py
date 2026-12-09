from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from pydantic import BaseModel,Field
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=0)

class llm_schema(BaseModel):
    setup:str=Field(description="setup for the joke")
    punchline:str=Field(description="punchline for the joke")
llm_structured_output=llm.with_structured_output(llm_schema)
response=llm_structured_output.invoke("tell me a joke")
print(response)
