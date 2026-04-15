# 내비게이션 바
# routes/const.py

# 모든 페이지 상단에 들어갈 공통 헤더 (모바일 설정 포함)
HEADER = """
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <style>
        body { 
            margin: 0; 
            padding: 0; 
            font-family: 'Apple SD Gothic Neo', sans-serif; 
            background-color: #f5f5f5; 
            display: flex;
            justify-content: center;
        }
        .mobile-container {
            width: 100%;
            max-width: 480px; /* 모바일 폰 규격으로 제한 */
            min-height: 100vh;
            background-color: #ffffff;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            position: relative;
            padding-bottom: 70px; /* 내비바 공간 */
            box-sizing: border-box;
        }
    </style>
</head>
"""

# 하단 내비게이션 바 (디자인 개선)
NAV_BAR = """
<div style="position: fixed; bottom: 0; left: 50%; transform: translateX(-50%); width: 100%; max-width: 480px; background: white; border-top: 1px solid #eee; display: flex; justify-content: space-around; padding: 10px 0; z-index: 9999;">
    <a href="/search" style="text-decoration: none; color: #333; font-size: 12px; text-align: center;">🔍<br>검색</a>
    <a href="/map" style="text-decoration: none; color: #333; font-size: 12px; text-align: center;">📍<br>지도</a>
    <a href="/menu" style="text-decoration: none; color: #333; font-size: 12px; text-align: center;">👤<br>메뉴</a>
</div>
"""