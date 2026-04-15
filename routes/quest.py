# 도전과제 페이지
# routes/chat.py, routes/auth.py, routes/quest.py 공통 뼈대
from fastapi import APIRouter
router = APIRouter()

@router.get("/")
async def index():
    return {"message": "이 페이지는 도전과제 입니다."}