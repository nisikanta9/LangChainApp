from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
# from langchain_ollama import ChatOllama
# from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
load_dotenv()

# Initialize LLM
llm=ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite"
)
# llm=ChatOllama(
#     model = "llama3.2"
# )
# llm=ChatOpenAI(
#     model = "gpt-4o-mini"
# )

# Create Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system","You are a helpful AI Assistant"),
    ("human","{question}")
])

# Output Parser
parser = StrOutputParser()

# Create the langchain pipeline
chain = prompt | llm | parser

# Backend function
def get_response(question):
    response = chain.invoke({
        "question":question
    })
    return response
