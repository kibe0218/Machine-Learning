from src.data_collection.fetch_data import fetch_data
from src.util.save_csv import save_csv
from src.data_collection.convert_data import convert_data

## データをDBからFetchし、DATAFRAMEにしたうえでcsvに保存する
def main():
    data = fetch_data(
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