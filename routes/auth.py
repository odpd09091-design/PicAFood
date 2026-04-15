# 세션을 이용한 로그인/로그아웃 처리
# routes/chat.py, routes/auth.py, routes/quest.py 공통 뼈대
from fastapi import APIRouter
router = APIRouter()

@router.get("/")
async def index():
    return {"message": "이 페이지는 로그인 페이지 입니다."}