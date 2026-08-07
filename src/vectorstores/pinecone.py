import os
from src.config.settings import settings
from langchain_pinecone import PineconeVectorStore
from src.config.embeddings import embeddings
from fastapi import HTTPException

vector_store =PineconeVectorStore(
        index_name=settings.PINECONE_INDEX_NAME,
        embedding=embeddings
    )
def get_vectorstore():
    
    return vector_store
def store_in_pinecone(chunks,user_id):
    try:

        vector_store=PineconeVectorStore.from_documents(
            documents=chunks,
            embedding=embeddings,
            index_name=settings.PINECONE_INDEX_NAME
        )
        return {
            "status":True
        }
    except Exception as e:
        raise HTTPException(
        status_code=500,
        detail=f"Pinecone Error: {str(e)}"
)


def get_retriver(user_id:str):
    vectordb=get_vectorstore()

    retriever = vectordb.as_retriever(
        search_type="mmr",
          search_kwargs={"k": 5,"fetch_k": 20,"filter":{
            "user_id":user_id
        }}
    )

    return retriever