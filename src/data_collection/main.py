from src.config.URL import API_URL 
from src.data_collection.fetch_data import fetch_data


## データをDBからFetchする
def main(start_time, end_time):

    data = fetch_data(start_time, end_time, API_URL)
    if data is None:
        print("🔴 データ取得に失敗しました")
        return
    elif len(data) == 0:
        print("🟡 新しいデーターはありません")
        return

    return data

if __name__ == "__main__":
    main()