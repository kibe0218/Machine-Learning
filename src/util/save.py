import joblib

from src.config.paths import DATA_DIR, MODEL_DIR


def save_csv(df, path, mode):
    data_path = DATA_DIR / path
    if not df.empty:
        df.to_csv(
            data_path,
            mode=mode,
            header=(mode == "w" or not data_path.exists()),
            index=False
        )
        print("🟢 CSVへの保存が完了しました")
    else:
        print("🟡 保存するデータがありません")

def save_joblib(model, model_file, scaler, scaler_file):
    model_path = MODEL_DIR / model_file
    scaler_path = MODEL_DIR / scaler_file

    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)
    print("🟢 Joblibファイルへの保存が完了しました")


