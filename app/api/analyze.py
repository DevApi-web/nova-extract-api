from fastapi import APIRouter
from app.services.website_service import WebsiteService

router = APIRouter()


@router.get("/extract")
def extract(url: str):
    return WebsiteService.extract(url)