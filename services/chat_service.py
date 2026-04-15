# services/chat_service.py
import os
import google.generativeai as genai
from dotenv import load_dotenv
from kakao_map import search_restaurant 

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# 함수 이름을 routes/chat.py에서 부르는 이름과 똑같이 맞춰야 합니다!
def get_chat_response(user_question, current_food_info):
    try:
        model = genai.GenerativeModel('models/gemini-2.0-flash-lite')
        
        # 현재 분석된 정보를 변수에 담음
        menu = current_food_info.get('menu', '음식')
        res = current_food_info.get('restaurant', '')

        system_prompt = f"""
        당신은 음식 전문가입니다. 현재 분석된 음식은 '{menu}'이며, 위치는 '{res}'입니다.
        
        [지침]
        1. 답변은 무조건 1~2문장으로 짧게 하세요.
        2. 다른 식당이나 근처 맛집을 검색해야 할 때는 반드시 아래 형식을 지키세요.
           형식: [SEARCH:지역명 + 음식명 + 맛집]
           예: 사용자가 "다른데 검색해줘"라고 하면 현재 위치가 강남일 때 [SEARCH:강남 떡볶이 맛집]
        3. 단순한 "지역별 추천" 같은 모호한 단어는 절대 사용하지 마세요.
        """
        
        response = model.generate_content([system_prompt, user_question])
        ai_text = response.text.strip()
        
        search_query = None
        if "[SEARCH:" in ai_text:
            search_query = ai_text.split("[SEARCH:")[1].split("]")[0]
            ai_text = ai_text.split("[SEARCH:")[0].strip()
            
        return {"answer": ai_text, "search_query": search_query}
    except Exception as e:
        return {"answer": "잠시 후 다시 시도해주세요.", "search_query": None}