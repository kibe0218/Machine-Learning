import pandas as pd


def create_feature(df, resample_interval, feature_config):

    print("🟡 特徴量を作成中...")

    # 🌡️ 10秒間隔で温度データを平均化
    df = (
        df.set_index("timestamp")
        .resample(resample_interval)
        .agg({
            "outside_temp": "mean",
            "inside_temp": "mean"
        })
        .dropna()
        .reset_index()
    )

    print(f"🟢 10秒間隔の平均化後のデータ件数: {len(df)}件")

    # 📊 設定された計算関数を順番に実行
    for feature_name, calculation in feature_config.items():
        df[feature_name] = calculation(df)

    # 🧹 欠損値のあるデータを削除
    all_feature_columns = [
        name for name in feature_config
        if name != "elapsed_seconds"
    ]

    before_count = len(df)
    df = df.dropna(subset=all_feature_columns).copy()

    removed_count = before_count - len(df)

    print(f"🟡 特徴量を計算できなかったデータの削除件数: {removed_count}件")
    print(f"🟢 特徴量の作成完了後のデータ件数: {len(df)}件")

    return df