from langchain_huggingface import HuggingFaceEndpoint
from src.config.settings import settings

class AgentConfig:
    def __init__(self):
        self.huggingFace_api_key = settings.HUGGINGFACEHUB_API_TOKEN
        self.llm = self._init_llm()
    def _init_llm(self):
        return HuggingFaceEndpoint(
            repo_id=settings.HF_LLM_REPO_ID,
            task=settings.HF_LLM_TASK,
            max_new_tokens=settings.HF_LLM_MAX_NEW_TOKENS,
            temperature=settings.HF_LLM_TEMPERATURE,
            huggingfacehub_api_token=self.huggingFace_api_key
        )