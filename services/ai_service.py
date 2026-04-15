# 사진 분석 ai
import os
import io
import json
import google.generativeai as genai  # 호출 방식을 바꿨습니다
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

# API 키 설정
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_food_image(image_content):
    try:
        image = Image.open(io.BytesIO(image_content))
        
        # 모델 설정 (flash 모델 사용)
        model = genai.GenerativeModel('models/gemini-2.0-flash-lite')
        
        prompt = """
        사진 속 음식을 분석해서 다음 정보를 한국어 JSON 형식으로만 답해줘.
        {
            "restaurant": "식당 이름(모르면 '정보 없음')",
            "menu": "음식 이름",
            "description": "음식에 대한 짧은 설명"
        }
        """
        
        # 분석 요청
        response = model.generate_content([prompt, image])
        
        # JSON 파싱 및 정리
        clean_json = response.text.strip().replace("```json", "").replace("```", "")
        return json.loads(clean_json)
    
    except Exception as e:
        print(f"AI 분석 오류: {e}")
        return {
            "restaurant": "정보 없음",
            "menu": "분석 실패",
            "description": f"오류 발생: {str(e)}"
        }