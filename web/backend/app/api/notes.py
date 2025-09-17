from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def list_notes():
    return {"message": "Notes API - Coming Soon"}
