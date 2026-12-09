from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda,RunnableBranch
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=1)

classifier_chain=classifier_prompt|llm|str_parser
def classify(text):
    sentiment=classifier_chain.invoke({"text":text}).strip().upper()
    return{
        "text":text,
        "sentiment":sentiment
    }
    
output_parser=StrOutputParser()

classify runnable = RunnableLambda(classify)

posittive_chain = Runnnable(
    lambda x: f"POSITIVE REVIEW:{x['text']}"
)

negative_chain = Runnnable(
    lambda x: f"NEGATIVE REVIEW:{x['text']}"
)

branch = RunnableBranch(
    ("POSITIVE",posittive_chain),
    ("NEGATIVE",negative_chain)
)

conditional_chain=RunnableBranch(
    (lambda x: x['sentiment'] == 'POSITIVE',posittive_chain),
    (lambda x: x['sentiment'] == 'NEGATIVE',negative_chain),
    RunnableLambda(lambda x: "unknown sentiment")
)
final_chain=classify_runnablle|conditional_chain

print(final_chain.invoke({"this movie was amazing"}))
print(final_chain.invoke({"this movie was boring"}))