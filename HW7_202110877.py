import requests
import pandas as pd
from datetime import datetime, timedelta
import urllib.parse

SERVICE_KEY = "e702380b19f378e9884875378362ca02d5ed5423c4c8fadb8192802c8f60480b"  # 네가 준 키 그대로 사용
STN_ID = "108"
BASE_URL = "https://apis.data.go.kr/1360000/AsosHourlyInfoService/getWthrDataList"

def fetch_asos(start_dt, end_dt):
    """ASOS 시간별 API 요청 함수"""

    # 🔥 핵심: Encoding 키를 URL 인코딩해야 정상 응답이 옴
    encoded_key = urllib.parse.quote(SERVICE_KEY)

    params = {
        "serviceKey": encoded_key,
        "pageNo": "1",
        "numOfRows": "300",
        "dataType": "JSON",
        "dataCd": "ASOS",
        "dateCd": "HR",
        "startDt": start_dt.strftime("%Y%m%d"),
        "startHh": start_dt.strftime("%H"),
        "endDt": end_dt.strftime("%Y%m%d"),
        "endHh": end_dt.strftime("%H"),
        "stnIds": STN_ID
    }

    res = requests.get(BASE_URL, params=params)
    print("HTTP Status:", res.status_code)
    print("Raw Response Preview:", res.text[:200])   # 디버깅용

    data = res.json()  # 이제 JSONDecodeError 발생하지 않음
    return pd.DataFrame(data["response"]["body"]["items"]["item"])

# ---------------------------------------------------
# 요청 1: 2024-12-04 15시~18시
# ---------------------------------------------------
start1 = datetime(2024, 12, 4, 15)
end1   = datetime(2024, 12, 4, 18)
df1 = fetch_asos(start1, end1)

# ---------------------------------------------------
# 요청 2: 2025-06-04 12시~16시
# ---------------------------------------------------
start2 = datetime(2025, 6, 4, 12)
end2   = datetime(2025, 6, 4, 16)
df2 = fetch_asos(start2, end2)

# ---------------------------------------------------
# 요청 3: 제출일 기준 2일 전, 00~03시 자동 계산
# ---------------------------------------------------
submit_date = datetime.today()
target_date = submit_date - timedelta(days=2)

start3 = datetime(target_date.year, target_date.month, target_date.day, 0)
end3   = datetime(target_date.year, target_date.month, target_date.day, 3)
df3 = fetch_asos(start3, end3)

# ---------------------------------------------------
# 출력 및 저장
# ---------------------------------------------------
print("데이터1:", len(df1))
print("데이터2:", len(df2))
print("데이터3:", len(df3))

df1.to_csv("asos_2024_1204_15_18.csv", index=False, encoding="utf-8-sig")
df2.to_csv("asos_2025_0604_12_16.csv", index=False, encoding="utf-8-sig")
df3.to_csv("asos_submit_minus2_0003.csv", index=False, encoding="utf-8-sig")

print("✔ CSV 파일 3개 저장 완료.")
