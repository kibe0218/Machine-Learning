from src.config.data_range import TESTDATA_RANGES
from src.config.feature_config import RESAMPLE_INTERVAL, TRAIN_FEATURES

from src.util.lap_time import lap_time
from src.util.save import load_csv, save_csv
from src.train.main import main as train_main
from src.Inference.main import main as inference_main

FEATURE_FILE = "feature_data.csv"
RESULT_FILE = "result.csv"

def training(train_features, traindata_range, testdata_ranges):

    df = load_csv(FEATURE_FILE)

    for start_time, end_time in traindata_range:

        # モデル学習
        model, scaler = train_main(df, train_features)
        lap_time("モデル学習")

        for start_time, end_time in testdata_ranges:

            # 推論
            result = inference_main(df, train_feature, model, scaler)
            save_csv(result, RESULT_FILE, "w")
            lap_time("推論")


if __name__ == "__main__":
    training(TRAIN_FEATURES, TESTDATA_RANGES)