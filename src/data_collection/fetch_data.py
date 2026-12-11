import requests
import pandas as pd


## jsonデータを返す
def fetch_data(start_time, end_time, url):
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

        return data

    except requests.exceptions.RequestException as e:
        print("🔴 API接続エラー:", e)
        return None