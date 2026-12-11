from project.src.Inference.predict import predict_data
from src.util.save import save_joblib
from src.train.train_model import train_model

MODEL_FILE = "model.joblib"
SCALER_FILE = "scaler.joblib"


# jsonデータをDataFrameに変換し、欠損値を削除してCSVに保存する
def main(df, train_features):

    try:
        model, scaler = train_model(df[train_features], "rbf", "scale", 0.05)
    except Exception as e:
        print(f"🔴 学習に失敗しました: {e}")
        raise

    return model, scaler

if __name__ == "__main__":
    main()