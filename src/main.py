from src.data_collection.main import main as fetch_main
from src.data_processing.main import main as process_main
from src.feature_engineering.main import main as feature_main
from src.train.main import main as train_main
from src.Inference.main import main as inference_main
from src.config.data_range import START_TIME, END_TIME
from src.config.feature_config import RESAMPLE_INTERVAL, FEATURE_CONFIG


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
    df = feature_main(df, RESAMPLE_INTERVAL, FEATURE_CONFIG)

    # モデル学習
    model, scaler = train_main(df)

    # 推論
    inference_main(df, model, scaler)


if __name__ == "__main__":
    main()