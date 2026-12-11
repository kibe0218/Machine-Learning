import pandas as pd


def clean_data(df, required_column):

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce",
        utc=True
    )
    df["timestamp"] = df["timestamp"].dt.tz_convert("Asia/Tokyo")
    df["outside_temp"] = pd.to_numeric(
        df["outside_temp"],
        errors="coerce"
    )
    df["inside_temp"] = pd.to_numeric(
        df["inside_temp"],
        errors="coerce"
    )
    
    before_count = len(df)
    df = df.dropna(
        subset=required_column
    ).copy()
    removed_count = before_count - len(df)
    if removed_count > 0:
        print(f"🔴 欠損・変換不能データの削除: {removed_count}件")

    duplicate_count = df["timestamp"].duplicated().sum()
    if duplicate_count > 0:
        raise ValueError(f"🔴 同じタイムスタンプのデータ: {duplicate_count}件")

    df = df.sort_values("timestamp").reset_index(drop=True)
    return df