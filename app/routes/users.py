from fastapi import APIRouter, Depends
from app.core.database import get_db

router = APIRouter()

@router.get("/")
async def get_users(db=Depends(get_db)):
    return [{"id": 1, "name": "Admin User"}]