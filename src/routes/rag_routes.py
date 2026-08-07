from fastapi import APIRouter
from src.schemas.chat_schema import ChatRequest
from src.service.rag_service import mychat

from src.service.pdf_service import save_file
from src.vectorstores.pinecone import get_retriver

ragrouter = APIRouter(prefix="/rag",tags=["rag"])

@ragrouter.post("/chat")
async def ask_agent(data:ChatRequest):
    retriever = get_retriver(data.user_id) 

    
    
    ai_response = mychat(data.message, retriever)

    return {
        "question": data.message,
        "reply": ai_response
    }

