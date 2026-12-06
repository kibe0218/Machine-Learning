from src.data_collection.fetch_data import fetch_data
from src.util.save_csv import save_csv
from src.data_collection.convert_data import convert_data

## データをDBからFetchし、DATAFRAMEにしたうえでcsvに保存する
def main():
    data = fetch_data(
        "2026-12-06T14:00:00+09:00",
        "2026-12-06T15:00:00+09:00"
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

    save_csv(df, "temperature_data.csv", "w")
    # 🌡️ APIから取得したデータを確認
    print(f"🟡 API取得件数: {len(data)}件")
    print(f"🟡 最初のデータ: {data[0] if data else 'なし'}")
    print(f"🟡 最後のデータ: {data[-1] if data else 'なし'}")

    print(f"🟡 変換後のDataFrame行数: {len(df)}行")
    print(df.head(3))
    print(df.tail(3))

if __name__ == "__main__":
    main()