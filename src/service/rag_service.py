from src.config.llm import AgentConfig
from langchain_core.prompts import ChatPromptTemplate
from src.Prompts.Rag_prompt import RAG_PROMPT

agent_config = AgentConfig()

model = agent_config.llm
chain = RAG_PROMPT | model


def mychat(message: str, retriever) -> str:
    docs = retriever.invoke(message)

    context = "\n\n".join(doc.page_content for doc in docs)

    response = chain.invoke({"question": message, "context": context})

    return response.content
