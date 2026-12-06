
def create_features(df):

    print("🟡 特徴量を作成中...")

    df["temp_diff"] = (
        df["outside_temp"] - df["inside_temp"]
    )
    elapsed_seconds = (
        df["timestamp"].diff().dt.total_seconds()
    )

    # 🌡 外気温の変化速度（℃/秒）
    df["outside_rate"] = (
        df["outside_temp"].diff() / elapsed_seconds
    )

    # 🌡 槽内温度の変化速度（℃/秒）
    df["inside_rate"] = (
        df["inside_temp"].diff() / elapsed_seconds
    )

    # 🔍 変化速度を計算できない行を削除
    before_count = len(df)

    df = df.dropna(
        subset=["outside_rate", "inside_rate"]
    ).copy()

    removed_count = before_count - len(df)

    print(f"🟡 変化速度を計算できない行の削除: {removed_count}件")

    return df
