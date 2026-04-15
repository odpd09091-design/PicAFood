# kakao_map.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# .env 파일에 KAKAO_REST_KEY="본인의_REST_API_키"가 있어야 합니다.
REST_API_KEY = os.getenv("KAKAO_REST_KEY")

def search_restaurant(query):
    """
    식당 이름을 입력받아 카카오 API로 검색하여 위도(y), 경도(x)를 반환합니다.
    """
    if not query or query == "정보 없음":
        return None

    url = "https://dapi.kakao.com/v2/local/search/keyword.json"
    headers = {"Authorization": f"KakaoAK {REST_API_KEY}"}
    params = {"query": query, "size": 1}

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()

        if data['documents']:
            place = data['documents'][0]
            return {
                "name": place['place_name'],
                "x": place['x'],  # 경도
                "y": place['y'],  # 위도
                "address": place['address_name']
            }
        return None
    except Exception as e:
        print(f"카카오 지도 검색 오류: {e}")
        return None