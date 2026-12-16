import pandas as pd

from src.config.paths import DATA_DIR


def load_csv(path):

    csv_path = DATA_DIR / path
    if not csv_path.exists():
        raise FileNotFoundError(f"🔴 読み込むファイルが見つかりません: {csv_path}")

    df = pd.read_csv(csv_path)

    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            errors="coerce",
            utc=True
        ).dt.tz_convert("Asia/Tokyo")

    return df