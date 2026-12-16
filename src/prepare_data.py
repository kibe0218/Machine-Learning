from src.config.data_range import START_TIME, END_TIME
from src.config.feature_config import RESAMPLE_INTERVAL, FEATURE_CONFIG

from src.util.lap_time import lap_time
from src.util.save import save_csv

from src.data_collection.main import main as fetch_main
from src.data_processing.main import main as process_main
from src.feature_engineering.main import main as feature_main

FEATURE_FILE = "feature_data.csv"



def prepare_data(resample_interval, start_time, end_time):


    # データ収集
    data = fetch_main(start_time, end_time)
    lap_time("データ収集")

    # データ前処理
    df = process_main(data)
    lap_time("データ前処理")

    # 特徴量作成
    df = feature_main(df, resample_interval, FEATURE_CONFIG)
    save_csv(df, FEATURE_FILE, "w")
    lap_time("特徴量作成")

    return df

if __name__ == "__main__":
    prepare_data(RESAMPLE_INTERVAL, START_TIME, END_TIME)