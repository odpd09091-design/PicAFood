from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from .const import NAV_BAR, HEADER

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def chat_page(request: Request, food: str = "정보 없음", res: str = "정보 없음"):
    return f"""
    <html>
        {HEADER}
        <body>
            <div class="mobile-container">
                <div style="padding: 20px;">
                    <h2 style="text-align: center; color: #2ecc71;">🤖 푸드 챗봇</h2>
                    <div style="background: #e8f8f5; padding: 15px; border-radius: 12px; margin-bottom: 20px;">
                        <strong>분석된 음식:</strong> {food} <br>
                        <small style="color: #666;">📍 현재 위치: {res}</small>
                    </div>
                    
                    <div id="chat-box" style="height: 400px; overflow-y: auto; background: #fff; border: 1px solid #ddd; border-radius: 12px; padding: 15px; margin-bottom: 15px; display: flex; flex-direction: column; gap: 10px;">
                        <div style="align-self: flex-start; background: #f1f1f1; padding: 10px; border-radius: 10px; max-width: 80%;">
                            안녕하세요! <b>{food}</b>에 대해 궁금한 점을 짧게 물어봐 주세요. 맛집 추천 시 지도로 이동합니다!
                        </div>
                    </div>

                    <div style="display: flex; gap: 10px;">
                        <input type="text" id="user-input" placeholder="질문을 입력하세요..." style="flex: 1; padding: 12px; border: 1px solid #ddd; border-radius: 8px;">
                        <button onclick="sendMessage()" style="padding: 10px 20px; background: #2ecc71; color: white; border: none; border-radius: 8px; font-weight: bold;">전송</button>
                    </div>
                </div>
                {NAV_BAR}
            </div>
            
            <script>
                async function sendMessage() {{
                    const input = document.getElementById('user-input');
                    const chatBox = document.getElementById('chat-box');
                    const text = input.value.trim();
                    if (!text) return;

                    // 1. 내 메시지 추가 (이건 유지해야 대화 흐름이 보입니다!)
                    chatBox.innerHTML += `<div style="align-self: flex-end; background: #2ecc71; color: white; padding: 10px; border-radius: 10px; max-width: 80%; font-size: 14px;">${{text}}</div>`;
                    input.value = '';
                    chatBox.scrollTop = chatBox.scrollHeight;

                    try {{
                        const response = await fetch('/chat/ask', {{
                            method: 'POST',
                            headers: {{ 'Content-Type': 'application/x-www-form-urlencoded' }},
                            body: new URLSearchParams({{
                                'user_question': text,
                                'food_name': '{food}',
                                'res_name': '{res}'
                            }})
                        }});
                        const data = await response.json();

                        // [핵심] 만약 AI가 검색이 필요하다고 판단했다면? 지도(result) 페이지로 이동!
                        if (data.search_query) {{
                            window.location.href = `/result/?food=${{encodeURIComponent(data.search_query)}}`;
                            return;
                        }}

                        // 일반 대화인 경우 짧게 출력
                        chatBox.innerHTML += `<div style="align-self: flex-start; background: #e8f8f5; padding: 10px; border-radius: 10px; max-width: 80%; font-size: 14px;"><b>AI:</b> ${{data.answer}}</div>`;
                        chatBox.scrollTop = chatBox.scrollHeight;
                    }} catch (e) {{
                        console.error(e);
                        chatBox.innerHTML += `<p style="color: red; text-align:center; font-size: 12px;">오류가 발생했습니다.</p>`;
                    }}
                }}

                document.getElementById('user-input').addEventListener('keypress', function(e) {{
                    if (e.key === 'Enter') sendMessage();
                }});
            </script>
        </body>
    </html>
    """

@router.post("/ask")
async def ask_chatbot(user_question: str = Form(...), food_name: str = Form(...), res_name: str = Form(...)):
    food_info = {"menu": food_name, "restaurant": res_name}
    from services.chat_service import get_chat_response 
    # 서비스로부터 딕셔너리 형태의 결과(answer, search_query)를 받습니다.
    res_data = get_chat_response(user_question, food_info)
    return JSONResponse(content=res_data)