from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PINECONE_INDEX_NAME:str
    HF_LLM_TEMPERATURE:float
    HUGGINGFACEHUB_API_TOKEN:str
    HF_LLM_REPO_ID:str
    HF_LLM_TASK:str
    HF_LLM_MAX_NEW_TOKENS:int
    HF_EMBEDDING_MODEL:str
    PINECONE_API_KEY:str
    PINECONE_CLOUD:str
    PINECONE_REGION:str
    PINECONE_DIMENSION:int
    PINECONE_METRIC:str
    MONGODB_URI:str
    MONGODB_DB_NAME:str
    RAG_TOP_K: int
    CHAT_HISTORY_LIMIT: int
    CHUNK_SIZE: int
    CHUNK_OVERLAP: int
    FIRECRAWL_API_KEY:str
    LANGSMITH_TRACING:bool
    LANGSMITH_ENDPOINT:str
    LANGSMITH_API_KEY:str
    GROQ_API_KEY:str
    GROQ_LLM_MODEL:str
    GROQ_LLM_TEMPERATURE:float
    GROQ_LLM_MAX_NEW_TOKENS:int
    LANGSMITH_PROJECT:str

settings = Settings()