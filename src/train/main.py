from src.config.feature_config import FEATURE_COLUMNS
from src.util.save import save_joblib
from src.train.train_model import train_model

MODEL_FILE = "model.joblib"
SCALER_FILE = "scaler.joblib"


# jsonデータをDataFrameに変換し、欠損値を削除してCSVに保存する
def main(df):

    model, scaler = train_model(df[FEATURE_COLUMNS], "rbf", "scale", 0.05)
    save_joblib(model, MODEL_FILE, scaler, SCALER_FILE)
    return model, scaler


if __name__ == "__main__":
    main()