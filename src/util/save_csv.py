from src.config.config import DATA_DIR

def save_csv(df, path, mode):
    csv_path = DATA_DIR / path
    if not df.empty:
        df.to_csv(
            csv_path,
            mode=mode,
            header=(mode == "w" or not csv_path.exists()),
            index=False
        )
        print("🟢 CSVへの保存が完了しました")
        print(f"🟡 保存先: {csv_path.resolve()}")
        print(f"🟡 保存前のファイル存在: {csv_path.exists()}")
    else:
        print("🟡 保存するデータがありません")
