from fastapi import APIRouter

from auth_router import router as auth_router
from crud_router import router as book_router

api_router = APIRouter()


@api_router.get("/")
async def root():
    return {"message": "Are you ready!"}


api_router.include_router(book_router)
api_router.include_router(auth_router)
