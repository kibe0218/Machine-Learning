from src.config.data_schema import REQUIRED_COLUMN,SENSOR_MAPPING
from project.src.util.save import save_csv
from src.data_processing.convert_data import convert_data
from src.data_processing.clean_data import clean_data

SAVE_FILE = "temperature_data.csv"


# jsonデータをDataFrameに変換し、欠損値を削除してCSVに保存する
def main(data):

    df = convert_data(data, SENSOR_MAPPING)
    if df.empty:
        return
    
    df = clean_data(df, REQUIRED_COLUMN)

    save_csv(df, SAVE_FILE, "w")

    print(f"🟡 API取得件数: {len(data)}件")
    print(df.head(3))
    print(df.tail(3))

    return df


if __name__ == "__main__":
    main()

