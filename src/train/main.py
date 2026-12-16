from src.train.train_model import train_model

MODEL_FILE = "model.joblib"
SCALER_FILE = "scaler.joblib"


# jsonデータをDataFrameに変換し、欠損値を削除してCSVに保存する
def main(df, train_features, kernel, gamma, nu):

    try:
        model, scaler = train_model(df[train_features], kernel, gamma, nu)
    except Exception as e:
        print(f"🔴 学習に失敗しました: {e}")
        raise

    return model, scaler

if __name__ == "__main__":
    main()