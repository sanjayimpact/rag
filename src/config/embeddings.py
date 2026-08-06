
from langchain_huggingface import HuggingFaceEmbeddings

from src.config.settings import settings

embeddings=HuggingFaceEmbeddings(
    model_name=settings.HF_EMBEDDING_MODEL
)
