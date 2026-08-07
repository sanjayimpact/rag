from fastapi import APIRouter
from src.schemas.upload_schema import UrlSchema
from src.loaders.webloader import load_url
webRouter = APIRouter()


@webRouter.post("/url")
async def webloader(data:UrlSchema):
    response = await load_url(data.url,data.userid)
    return response