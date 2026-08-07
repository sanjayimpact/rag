from langchain_groq import ChatGroq
from src.config.settings import settings

class AgentConfig:
    def __init__(self):
        self.groq_api_key = settings.GROQ_API_KEY
        self.llm = self._init_llm()

    def _init_llm(self):
        return ChatGroq(
            groq_api_key=self.groq_api_key,
            model=settings.GROQ_LLM_MODEL,
            temperature=settings.GROQ_LLM_TEMPERATURE,
            max_tokens=settings.GROQ_LLM_MAX_NEW_TOKENS,
        )