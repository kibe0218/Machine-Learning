from src.config.config import DATA_DIR

def save_csv(df, path, mode):
    csv_path = DATA_DIR / path
    csv_path.pate
    if not df.empty:
        df.to_csv(
            csv_path,
            mode=mode,
            header=(mode == "w" or not csv_path.exists()),
            index=False
        )
        print("🟢 CSVへの保存が完了しました")
    else:
        print("🟡 保存するデータがありません")
