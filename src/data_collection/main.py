from project.src.feature_engineering.create_feature import create_feature
from src.config.URL import API_URL 
from src.data_collection.fetch_data import fetch_data


## データをDBからFetchする
def main(start_time, end_time):

    try:
        data = fetch_data(start_time, end_time, API_URL)
        if data is None:
            print("🔴 データ取得に失敗しました")
            raise
        elif len(data) == 0:
            print("🔴 新しいデーターはありません")
            raise
    except Exception as e:
        print(f"🔴 フェッチに失敗しました: {e}")
        raise

    return data

if __name__ == "__main__":
    main()