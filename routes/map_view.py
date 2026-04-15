# 전체 지도 페이지
from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from .const import NAV_BAR

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def map_index():
    return f"""
    <html>
        <body style="text-align:center; padding-top:50px;">
            <h1>📍 지도 페이지</h1>
            <p>카카오 지도가 여기에 꽉 차게 들어갈 예정입니다.</p>
            <div style="width:100%; height:300px; background:#eee; line-height:300px;">지도 영역</div>
            {NAV_BAR}
        </body>
    </html>
    """