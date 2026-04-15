import google.generativeai as genai
import os
from dotenv import load_dotenv

# .env 파일에서 키를 읽어옵니다
load_dotenv()

# 직접 API 키를 넣어주거나 환경 변수를 불러옵니다
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# 모델 목록 출력
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)