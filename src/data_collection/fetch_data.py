import requests
import pandas as pd
from src.util.save_csv import save_csv
from src.data_collection.convert_data import convert_data

API_URL = "http://192.168.10.114:8080/api/v2"

## 🌡️ 温度データ取得
def fetch_temperature_data(start_time, end_time):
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

        print(f"🟢 {len(data)}件取得成功")
        return data

    except requests.exceptions.RequestException as e:
        print("🔴 API接続エラー:", e)
        return None

def main():
    data = fetch_temperature_data(
        "2026-12-03T18:00:00+09:00",
        "2026-12-03T19:00:00+09:00"
    )
    if data is None:
        print("🔴 データ取得に失敗しました")
        return
    elif len(data) == 0:
        print("🟡 新しいデーターはありません")
        return

    df = convert_data(data)
    if df.empty:
        return

    save_csv(df, "temperature_data.csv", "a")

if __name__ == "__main__":
    main()