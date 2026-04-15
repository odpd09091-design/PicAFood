import os
import time
from fastapi import APIRouter, File, UploadFile, Request, Form
from fastapi.responses import HTMLResponse
from .const import NAV_BAR, HEADER
from services.ai_service import analyze_food_image
from kakao_map import search_restaurant

router = APIRouter()

# 환경 변수에서 카카오 JavaScript 키 가져오기
JS_KEY = os.getenv("KAKAO_JS_KEY")

# 1. [GET] 챗봇 등에서 검색어로 넘어올 때 (유사 맛집 검색)
@router.get("/", response_class=HTMLResponse)
async def show_search_result(request: Request, food: str = "정보 없음"):
    # 1. 카카오 지도 검색 시도
    map_info = search_restaurant(food)
    
    # 검색 결과가 없을 경우 보정 (음식명만 왔을 때를 대비)
    if not map_info and "맛집" not in food:
        map_info = search_restaurant(f"{food} 맛집")

    # 2. 지도 스크립트 생성
    map_script = ""
    if map_info:
        map_script = f"""
        <div id="map" style="width:100%; height:200px; margin-top:15px; border-radius:12px; border:1px solid #eee;"></div>
        <script type="text/javascript" src="https://dapi.kakao.com/v2/maps/sdk.js?appkey={JS_KEY}&autoload=false"></script>
        <script>
            kakao.maps.load(function() {{
                var container = document.getElementById('map');
                var options = {{ center: new kakao.maps.LatLng({map_info['y']}, {map_info['x']}), level: 3 }};
                var map = new kakao.maps.Map(container, options);
                var marker = new kakao.maps.Marker({{ position: new kakao.maps.LatLng({map_info['y']}, {map_info['x']}) }});
                marker.setMap(map);
            }});
        </script>
        """

    # 3. 분석 결과와 동일한 레이아웃으로 반환
    return f"""
    <html>
        {HEADER}
        <body>
            <div class="mobile-container">
                <div style="padding: 20px;">
                    <h2 style="text-align: center; color: #e67e22;">🍴 새로운 추천 결과</h2>
                    
                    <div style="width: 100%; height: 180px; background: #fdf2e9; border-radius: 15px; display: flex; align-items: center; justify-content: center; font-size: 50px;">
                        📍
                    </div>
                    
                    <div style="margin-top: 20px; padding: 20px; background: #fff9f0; border-radius: 15px; border: 1px solid #ffe8cc;">
                        <p style="margin: 5px 0;"><strong>🏢 추천 식당:</strong> {map_info['place_name'] if map_info else '찾을 수 없음'}</p>
                        <p style="margin: 5px 0;"><strong>🍜 검색 키워드:</strong> {food}</p>
                        <p style="margin: 15px 0 5px 0; font-size: 14px; color: #555; line-height: 1.6;">
                            {food}와(과) 관련된 가장 인기 있는 장소를 찾아보았습니다. 위치 정보를 확인해보세요!
                        </p>
                    </div>

                    {map_script if map_info else "<p style='text-align:center; color:#999; margin-top:20px;'>📍 위치 정보를 찾을 수 없습니다.</p>"}

                    <a href="/chat?food={food}" style="display: block; margin-top: 20px; padding: 15px; background: #2ecc71; color: white; text-align: center; text-decoration: none; border-radius: 12px; font-weight: bold;">
                        🤖 이 식당에 대해 더 물어보기
                    </a>
                    
                    <a href="/search" style="display: block; text-align: center; margin-top: 15px; color: #888; font-size: 14px; text-decoration: none;">다시 검색하기</a>
                </div>
                {NAV_BAR}
            </div>
        </body>
    </html>
    """

# 2. [POST] 사진 업로드 시 (기존 분석 결과 출력)
@router.post("/process", response_class=HTMLResponse)
async def process_image(request: Request, file: UploadFile = File(...)):
    # 파일 저장 로직
    content = await file.read()
    filename = f"{int(time.time())}_{file.filename}"
    file_path = f"static/{filename}"
    with open(file_path, "wb") as f:
        f.write(content)

    # AI 분석
    data = analyze_food_image(content)
    res_name = data.get('restaurant', '정보 없음')
    menu_name = data.get('menu', '알 수 없음')
    description = data.get('description', '설명을 가져올 수 없습니다.')

    # 지도 검색
    map_info = search_restaurant(res_name) if res_name != "정보 없음" else None
    
    map_script = ""
    if map_info:
        map_script = f"""
        <div id="map" style="width:100%; height:200px; margin-top:15px; border-radius:12px; border:1px solid #eee;"></div>
        <script type="text/javascript" src="https://dapi.kakao.com/v2/maps/sdk.js?appkey={JS_KEY}&autoload=false"></script>
        <script>
            kakao.maps.load(function() {{
                var container = document.getElementById('map');
                var options = {{ center: new kakao.maps.LatLng({map_info['y']}, {map_info['x']}), level: 3 }};
                var map = new kakao.maps.Map(container, options);
                var marker = new kakao.maps.Marker({{ position: new kakao.maps.LatLng({map_info['y']}, {map_info['x']}) }});
                marker.setMap(map);
            }});
        </script>
        """

    return f"""
    <html>
        {HEADER}
        <body>
            <div class="mobile-container">
                <div style="padding: 20px;">
                    <h2 style="text-align: center; color: #e67e22;">🍴 분석 결과</h2>
                    <img src="/static/{filename}" style="width: 100%; border-radius: 15px; box-shadow: 0 4px 12px rgba(0,0,0,0.1);">
                    
                    <div style="margin-top: 20px; padding: 20px; background: #fff9f0; border-radius: 15px; border: 1px solid #ffe8cc;">
                        <p style="margin: 5px 0;"><strong>🏢 예상 식당:</strong> {res_name}</p>
                        <p style="margin: 5px 0;"><strong>🍜 메뉴 이름:</strong> {menu_name}</p>
                        <p style="margin: 15px 0 5px 0; font-size: 14px; color: #555; line-height: 1.6;">{description}</p>
                    </div>

                    {map_script if map_info else "<p style='text-align:center; color:#999; margin-top:20px; font-size:14px;'>📍 정확한 위치를 찾을 수 없습니다.</p>"}

                    <a href="/chat?food={menu_name}&res={res_name}" style="display: block; margin-top: 20px; padding: 15px; background: #2ecc71; color: white; text-align: center; text-decoration: none; border-radius: 12px; font-weight: bold;">
                        🤖 이 음식에 대해 더 물어보기
                    </a>
                    <a href="/search" style="display: block; text-align: center; margin-top: 15px; color: #888; font-size: 14px; text-decoration: none;">다시 검색하기</a>
                </div>
                {NAV_BAR}
            </div>
        </body>
    </html>
    """