from src.data_collection.main import main as fetch_main
from src.data_processing.main import main as process_main
from src.feature_engineering.main import main as feature_main
from src.config.data_range import START_TIME, END_TIME

SAVE_FILE = "features_data.csv"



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