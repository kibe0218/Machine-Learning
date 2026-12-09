from src.util.load import load_csv
from src.util.save import save_joblib
from src.train.train_model import train_model

MODEL_FILE = "model.joblib"
SCALER_FILE = "scaler.joblib"


# jsonデータをDataFrameに変換し、欠損値を削除してCSVに保存する
def main(df):

    model, scaler = train_model("rbf", "scale", 0.05)

    # 🔍 学習データに対する判定結果
    predictions = model.predict(
        scaler.transform(X)
    )

    normal_count = np.sum(predictions == 1)
    anomaly_count = np.sum(predictions == -1)

    print("\n========== 学習結果 ==========")
    print(f"学習データ件数: {len(X)}")
    print(f"正常判定: {normal_count}")
    print(f"異常判定: {anomaly_count}")

    # 💾 保存
    save_joblib(model, MODEL_FILE, scaler, SCALER_FILE)


if __name__ == "__main__":
    main()
