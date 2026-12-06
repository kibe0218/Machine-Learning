def features_test(df):

    print("🟡 特徴量を作成中...")

    # 🌡️ 10秒間隔で温度を平均化
    df = (
        df.set_index("timestamp")
        .resample("10s")
        .agg({
            "outside_temp": "mean",
            "inside_temp": "mean"
        })
        .dropna()
        .reset_index()
    )

    print(f"🟢 10秒平均データ: {len(df)}件")

    # 🌡️ 温度差
    df["temp_diff"] = (
        df["outside_temp"] - df["inside_temp"]
    )

    # 🌡️ 温度差の絶対値
    df["temp_diff_abs"] = df["temp_diff"].abs()

    # 🌡️ 温度比率
    df["temp_ratio"] = (
        df["outside_temp"] / df["inside_temp"]
    )

    # 🌡️ 温度の2乗
    df["inside_temp_squared"] = (
        df["inside_temp"] ** 2
    )

    df["outside_temp_squared"] = (
        df["outside_temp"] ** 2
    )

    # ⏱️ 時間間隔（秒）
    elapsed_seconds = (
        df["timestamp"].diff().dt.total_seconds()
    )

    # 📈 温度変化速度（℃/秒）
    df["outside_rate"] = (
        df["outside_temp"].diff() / elapsed_seconds
    )

    df["inside_rate"] = (
        df["inside_temp"].diff() / elapsed_seconds
    )

    df["temp_diff_rate"] = (
        df["temp_diff"].diff() / elapsed_seconds
    )

    # 📈 温度変化速度の絶対値
    df["inside_rate_abs"] = (
        df["inside_rate"].abs()
    )

    df["outside_rate_abs"] = (
        df["outside_rate"].abs()
    )

    # 📈 温度変化の加速度（℃/秒²）
    df["outside_acceleration"] = (
        df["outside_rate"].diff() / elapsed_seconds
    )

    df["inside_acceleration"] = (
        df["inside_rate"].diff() / elapsed_seconds
    )

    df["temp_diff_acceleration"] = (
        df["temp_diff_rate"].diff() / elapsed_seconds
    )

    # 📊 槽内温度の移動標準偏差
    # 10秒間隔なので30分=180件、60分=360件
    # df["inside_std_30m"] = (
    #     df["inside_temp"]
    #     .rolling(window=180)
    #     .std()
    # )

    # df["inside_std_60m"] = (
    #     df["inside_temp"]
    #     .rolling(window=360)
    #     .std()
    # )

    # 🧹 特徴量を計算できない行を削除
    feature_columns = [
        "outside_rate",
        "inside_rate",
        "temp_diff_rate",
        "outside_acceleration",
        "inside_acceleration",
        "temp_diff_acceleration",
        "inside_rate_abs",
        "outside_rate_abs",
        # "inside_std_30m",
        # "inside_std_60m",
    ]

    before_count = len(df)

    df = df.dropna(
        subset=feature_columns
    ).copy()

    removed_count = before_count - len(df)

    print(
        f"🟡 特徴量を計算できない行の削除: {removed_count}件"
    )

    print(
        f"🟢 特徴量の作成完了: {len(df)}件"
    )

    return df