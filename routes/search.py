# 검색 페이지, 사진 업로드 폼 작성
from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from .const import NAV_BAR, HEADER

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def search_index():
    return f"""
    <html>
        {HEADER}
        <body>
            <div class="mobile-container">
                <div style="padding: 40px 20px 20px 20px; text-align: center;">
                    <h1 style="color: #e67e22; margin-bottom: 5px;">PicAFood</h1>
                    <p style="color: #666; font-size: 14px;">오늘 먹은 음식 사진을 분석해 드릴게요!</p>
                </div>

                <div style="margin: 20px; padding: 30px 20px; border: 2px dashed #ddd; border-radius: 20px; text-align: center; background: #fafafa;">
                    <form action="/result/process" method="post" enctype="multipart/form-data">
                        <div style="margin-bottom: 20px;">
                            <label for="file-upload" style="display: inline-block; padding: 10px 20px; background: #eee; border-radius: 8px; cursor: pointer; font-size: 14px;">
                                📷 사진 선택하기
                            </label>
                            <input id="file-upload" type="file" name="file" accept="image/*" style="display: none;" onchange="updateFileName(this)">
                            <p id="file-name" style="margin-top: 10px; font-size: 12px; color: #888;">선택된 파일 없음</p>
                        </div>
                        
                        <button type="submit" style="width: 100%; padding: 15px; background: #e67e22; color: white; border: none; border-radius: 12px; font-size: 16px; font-weight: bold; cursor: pointer; box-shadow: 0 4px 6px rgba(230, 126, 34, 0.2);">
                            AI 분석 시작하기
                        </button>
                    </form>
                </div>

                <script>
                    function updateFileName(input) {{
                        const fileName = input.files[0] ? input.files[0].name : "선택된 파일 없음";
                        document.getElementById('file-name').innerText = fileName;
                    }}
                </script>

                {NAV_BAR}
            </div>
        </body>
    </html>
    """