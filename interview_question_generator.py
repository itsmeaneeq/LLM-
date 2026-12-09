from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Initialize the LLM
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.7)

# Create a prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are an expert technical interviewer."),
    ("human", "Generate a {difficulty} level coding interview question for the {language} programming language. Please provide the question, a brief explanation of what is expected, and a sample input/output. Do not provide the solution.")
])

# Create an output parser
output_parser = StrOutputParser()

# Create the chain
chain = prompt_template | llm | output_parser

if __name__ == "__main__":
    language = input("Enter the programming language (e.g., Python, Java, C++): ")
    difficulty = input("Enter the difficulty level (e.g., Easy, Medium, Hard): ")
    
    print("\nGenerating question...\n")
    
    # Invoke the chain with user inputs
    response = chain.invoke({
        "language": language,
        "difficulty": difficulty
    })
    
    print(response)
