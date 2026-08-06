from pydantic import BaseModel

class ChatRequest(BaseModel):
    message:str
    user_id:str
class ChatResponse(BaseModel):
    answer: str
    user_id:str