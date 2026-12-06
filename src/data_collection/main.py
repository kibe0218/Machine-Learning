from src.data_collection.fetch_data import fetch_data
from src.data_collection.convert_data import convert_data
from src.util.save_csv import save_csv


## データをDBからFetchし、DATAFRAMEにしたうえでcsvに保存する
def main(start_time, end_time):

    data = fetch_data(start_time, end_time)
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
    print(df.head(3))
    print(df.tail(3))

if __name__ == "__main__":
    main()