from src.config.data_schema import REQUIRED_COLUMN,SENSOR_MAPPING
from src.data_processing.convert_data import convert_data
from src.data_processing.clean_data import clean_data

SAVE_FILE = "temperature_data.csv"


# jsonデータをDataFrameに変換し、欠損値を削除してCSVに保存する
def main(data):

    try:
        df = convert_data(data, SENSOR_MAPPING)
        df = clean_data(df, REQUIRED_COLUMN)
        if df.empty:
            print("🔴 データ加工に失敗しました")
            raise
    except Exception as e:
        print(f"🔴 変換に失敗しました: {e}")
        raise
    
    return df


if __name__ == "__main__":
    main()

