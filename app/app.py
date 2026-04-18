from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from llm import get_llm
from prompt import get_prompt
from entity import ChatReq
import uvicorn
import os
from logger import logging
from dotenv import load_dotenv

load_dotenv()

# Optional: LangSmith Tracing
if os.getenv("LANGCHAIN_API_KEY"):
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

app = FastAPI(
    title="Arch 64 Chatbot",
    version="1.0",
    description="An intelligent chatbot API server powered by Gemini 2.5 and LangChain"
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")
logging.info("Initialized Arch 64 FastAPI server")

# Simple in-memory history (Note: This will be shared across all users)
history = []

llm = get_llm()
logging.info(f"Initialized Gemini LLM")

parser = StrOutputParser()
logging.info("Initialized output parser")

@app.get("/")
async def index():
    return FileResponse("static/index.html")

@app.post("/api/chatbot")
async def chatbot(chat_req: ChatReq):
    global history

    question = chat_req.question
    logging.info(f"Received Question: {question}")

    try:
        prompt = get_prompt()
        chain = prompt | llm | parser

        # Maintain last 10 messages for context
        current_history = history[-10:]

        response = chain.invoke({
            "history": current_history, 
            "question": [HumanMessage(content=question)]
        })
        
        logging.info(f"Arch 64 Response: {response}")

        # Update global history
        history.append(HumanMessage(content=question))
        history.append(AIMessage(content=response))

        return {
            "status": "success",
            "response": response
        }
    except Exception as e:
        logging.error(f"Error in chatbot endpoint: {str(e)}")
        return {
            "status": "fail",
            "response": str(e)
        }

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
