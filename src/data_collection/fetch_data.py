import requests
import pandas as pd

API_URL = "http://192.168.10.114:8080/api/v2"

## 🌡️ 温度データ取得
def fetch_data(start_time, end_time):
    print("🟡 API接続中...")
    try:
        response = requests.get(
            API_URL,
            params={
                "start_time": start_time,
                "end_time": end_time
            },
            timeout=10
        )
        response.raise_for_status()

        data = response.json()
        if data is None:
            data = []
        else:
            data = response.json()
        print(f"🟢 {len(data)}件取得")
        return data

    except requests.exceptions.RequestException as e:
        print("🔴 API接続エラー:", e)
        return None