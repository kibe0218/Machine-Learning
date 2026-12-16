from src.config.data_range import TRAINDATA_RANGES, TESTDATA_RANGES
from src.config.feature_config import TRAIN_FEATURES

from src.util.lap_time import lap_time
from src.util.load import load_csv
from src.util.save import save_csv
from src.util.extract_time_range import extract_time_range
from src.train.main import main as train_main
from src.Inference.main import main as inference_main

FEATURE_FILE = "feature_data.csv"
RESULT_FILE = "result.csv"

def training(train_features, traindata_ranges, testdata_ranges):

    df = load_csv(FEATURE_FILE)
    # 🟡 データ間隔の確認
    print(df["timestamp"].diff().value_counts().head(10))
    # モデル学習
    print("****学習開始****")
    train_df = extract_time_range(df, traindata_ranges)
    model, scaler = train_main(train_df, train_features, "rbf", "scale", 0.05)
    lap_time("モデル学習")

    # 推論
    print("****推論開始****")
    inference_df = extract_time_range(df, testdata_ranges)
    result = inference_main(inference_df, train_features, model, scaler)
    save_csv(result, RESULT_FILE, "w")
    lap_time("推論")


if __name__ == "__main__":
    training(TRAIN_FEATURES, TRAINDATA_RANGES, TESTDATA_RANGES )