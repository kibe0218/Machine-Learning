import requests
import pandas as pd

from src.config.URL import API_URL

## jsonデータを返す
def fetch_data(start_time, end_time, url):
    print("🟡 API接続中...")
    try:
        response = requests.get(
            url,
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

        print(f"🟢 {len(data)}件取得")
        return data

    except requests.exceptions.RequestException as e:
        print("🔴 API接続エラー:", e)
        return None