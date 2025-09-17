from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def list_branch_sessions():
    return {"message": "Branch Solver API - Coming Soon"}
