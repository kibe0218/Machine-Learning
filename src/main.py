from src.config.data_range import START_TIME, END_TIME
from src.config.feature_config import RESAMPLE_INTERVAL, FEATURE_CONFIG, TRAIN_FEATURES

from src.util.lap_time import lap_time
from src.util.save import save_csv

from src.data_collection.main import main as fetch_main
from src.data_processing.main import main as process_main
from src.feature_engineering.main import main as feature_main
from src.train.main import main as train_main
from src.Inference.main import main as inference_main

PROCESSED_FILE = "processed_data.csv"
FEATURE_FILE = "feature_data.csv"
RESULT_FILE = "result_data.csv"



def main(start_time, end_time, resample_interval):

    # データ収集
    data = fetch_main(start_time, end_time)
    lap_time("データ収集")

    # データ前処理
    df = process_main(data)
    save_csv(df, PROCESSED_FILE, "w")
    lap_time("データ前処理")

    # 特徴量作成
    df = feature_main(df, resample_interval, FEATURE_CONFIG)
    save_csv(df, FEATURE_FILE, "w")
    lap_time("特徴量作成")
    

    # モデル学習
    model, scaler = train_main(df, TRAIN_FEATURES)
    lap_time("モデル学習")

    # 推論
    result = inference_main(df, TRAIN_FEATURES, model, scaler)
    save_csv(result, RESULT_FILE, "w")
    lap_time("推論")


if __name__ == "__main__":
    main()