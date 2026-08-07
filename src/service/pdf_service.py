import os
import uuid

import shutil
from src.loaders.pdf_loader import load_pdf
from fastapi import HTTPException
#save file
UPLOAD_DIR = "uploads"
# ✅ Ensure directory exists
os.makedirs(UPLOAD_DIR, exist_ok=True)

async def save_file(file,user_id):
    
    fileid=str(uuid.uuid4())
    filename=f"{fileid}.pdf"
    file_path=os.path.join(UPLOAD_DIR,filename)
    try:
        with open(file_path,"wb") as buffer:
            shutil.copyfileobj(file.file,buffer)
        documents = load_pdf(file_path,user_id)
        
        return{
            "status":True,
            "file_id":fileid,
            "filename":filename,
            "path":file_path
    }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to save file: {str(e)}"
        )