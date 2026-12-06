from src.data_collection.main import main as fetch_main
from src.data_processing.main import main as process_main
from src.feature_engineering.main import main as feature_main

SAVE_FILE = "features_data.csv"

START_TIME = "2026-12-06T19:00:00+09:00"
END_TIME = "2026-12-06T20:00:00+09:00"

def main():

    # データ収集
    data = fetch_main(START_TIME, END_TIME)
    if data is None:
        return

    # データ前処理
    df = process_main(data)
    if df is None:
        return

    # 特徴量作成
    feature_main(df)

if __name__ == "__main__":
    main()