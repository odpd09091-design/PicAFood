# 메뉴 페이지, 로그인/마이 페이지, 도전과제 페이지로 이동 메뉴
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from .const import NAV_BAR

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def menu_index(request: Request):
    user = request.session.get("user", "게스트")
    return f"""
    <html>
        <body style="text-align:center; padding-top:50px;">
            <h1>👤 메뉴 페이지</h1>
            <p>접속 중인 유저: <b>{user}</b></p>
            <a href="/auth/login">로그인하러 가기</a> | <a href="/quest">도전과제 보기</a>
            {NAV_BAR}
        </body>
    </html>
    """