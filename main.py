import os
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from dotenv import load_dotenv

# 우리가 만든 라우터 조각들 가져오기
from routes import search, result, map_view, chat, menu_info, auth, quest

# .env 파일에 저장된 API 키 로드
load_dotenv()

app = FastAPI(title="PicAFood API")

# 1. 세션 미들웨어 설정 (로그인 정보 유지용)
# secret_key는 세션을 암호화할 때 쓰입니다. 보안을 위해 .env에 넣는 것이 좋지만
# 일단 실행을 위해 임의의 문자열을 넣었습니다.
app.add_middleware(SessionMiddleware, secret_key=os.getenv("SESSION_SECRET_KEY", "picafood-default-key"))

# 2. 정적 파일 설정 (업로드된 사진 등을 브라우저에 보여주기 위함)
# 프로젝트 폴더에 'static' 폴더가 반드시 있어야 합니다.
if not os.path.exists("static"):
    os.makedirs("static")
app.mount("/static", StaticFiles(directory="static"), name="static")

# 3. 라우터(페이지) 조각들 연결하기
# 각 파일에서 정의한 router 객체를 경로(prefix)와 함께 등록합니다.
app.include_router(search.router, prefix="/search", tags=["Search"])
app.include_router(result.router, prefix="/result", tags=["Result"])
app.include_router(map_view.router, prefix="/map", tags=["Map"])
app.include_router(chat.router, prefix="/chat", tags=["Chat"])
app.include_router(menu_info.router, prefix="/menu", tags=["Menu"])
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(quest.router, prefix="/quest", tags=["Quest"])

# 4. 루트(/) 접속 시 리다이렉트 설정
@app.get("/")
async def root():
    # 사용자가 접속하자마자 /search 페이지로 보내버립니다.
    return RedirectResponse(url="/search")

# 서버 실행 (터미널에서 python main.py로 실행 가능하게 함)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)