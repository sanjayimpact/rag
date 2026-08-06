from langchain_community.document_loaders import FireCrawlLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config.settings import settings
from src.vectorstores.pinecone import store_in_pinecone
from src.utils.textCleaner import clean_text,sanitize_metadata
async def load_url(url:str,userid:str):
    try:
        loader = FireCrawlLoader(
            url=url,
            api_key=settings.FIRECRAWL_API_KEY
        )
        
        all_chunks =[]

        splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=100,
                separators=["\n\n","\n","."," ", ""]
        )
        for doc in loader.lazy_load():
            doc.page_content = clean_text(doc.page_content)
            doc.metadata = sanitize_metadata(doc.metadata)
            doc.metadata["user_id"] = userid  
            doc.metadata["source"] = url
            chunks = splitter.split_documents([doc])
            for index, chunk in enumerate(chunks):
                chunk.metadata = sanitize_metadata(chunk.metadata)
                chunk.metadata["user_id"] = userid
                chunk.metadata["source"] = url
                chunk.metadata["chunk_number"] = index
            all_chunks.extend(chunks)
        
        store_in_pinecone(all_chunks)
        return {"status":True,"summary":"Ask a question about this page..."}
    except Exception as a:
        print(a)
        return {"status":False}
    