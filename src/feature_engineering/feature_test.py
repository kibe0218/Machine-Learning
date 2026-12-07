def features_test(df):

    print("🟡 特徴量を作成中...")

    # 🌡️ 10秒間隔で温度データを平均化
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

    print(f"🟢 10秒間隔の平均化後のデータ件数: {len(df)}件")

    # 🌡️ 外気温と槽内温度の差
    df["temp_diff"] = (
        df["outside_temp"] - df["inside_temp"]
    )

    # 🌡️ 温度差の絶対値
    df["temp_diff_abs"] = df["temp_diff"].abs()

    # 🌡️ 外気温と槽内温度の比率
    df["temp_ratio"] = (
        df["outside_temp"] / df["inside_temp"]
    )

    # 🌡️ 槽内温度の2乗
    df["inside_temp_squared"] = (
        df["inside_temp"] ** 2
    )

    # 🌡️ 外気温の2乗
    df["outside_temp_squared"] = (
        df["outside_temp"] ** 2
    )

    # ⏱️ 前のデータからの経過時間（秒）
    elapsed_seconds = (
        df["timestamp"].diff().dt.total_seconds()
    )

    # 📈 外気温の変化速度（℃/秒）
    df["outside_rate"] = (
        df["outside_temp"].diff() / elapsed_seconds
    )

    # 📈 槽内温度の変化速度（℃/秒）
    df["inside_rate"] = (
        df["inside_temp"].diff() / elapsed_seconds
    )

    # 📈 温度差の変化速度（℃/秒）
    df["temp_diff_rate"] = (
        df["temp_diff"].diff() / elapsed_seconds
    )

    # 📈 槽内温度の変化速度の絶対値
    df["inside_rate_abs"] = (
        df["inside_rate"].abs()
    )

    # 📈 外気温の変化速度の絶対値
    df["outside_rate_abs"] = (
        df["outside_rate"].abs()
    )

    # ⚡ 外気温の変化の加速度（℃/秒²）
    df["outside_acceleration"] = (
        df["outside_rate"].diff() / elapsed_seconds
    )

    # ⚡ 槽内温度の変化の加速度（℃/秒²）
    df["inside_acceleration"] = (
        df["inside_rate"].diff() / elapsed_seconds
    )

    # ⚡ 温度差の変化の加速度（℃/秒²）
    df["temp_diff_acceleration"] = (
        df["temp_diff_rate"].diff() / elapsed_seconds
    )

    # 📊 槽内温度の移動標準偏差
    # 10秒間隔の場合、30分間は180件、60分間は360件
    df["inside_std_30m"] = (
        df["inside_temp"]
        .rolling(window=180)
        .std()
    )

    df["inside_std_60m"] = (
        df["inside_temp"]
        .rolling(window=360)
        .std()
    )

    # 🧹 欠損値が発生した特徴量を指定
    feature_columns = [
        "outside_rate",
        "inside_rate",
        "temp_diff_rate",
        "outside_acceleration",
        "inside_acceleration",
        "temp_diff_acceleration",
        "inside_rate_abs",
        "outside_rate_abs",
        "inside_std_30m",
        "inside_std_60m",
    ]

    # 📊 削除前のデータ件数を記録
    before_count = len(df)

    # 🧹 指定した特徴量に欠損値がある行を削除
    df = df.dropna(
        subset=feature_columns
    ).copy()

    # 📊 削除したデータ件数を計算
    removed_count = before_count - len(df)

    print(
        f"🟡 特徴量を計算できなかったデータの削除件数: {removed_count}件"
    )

    print(
        f"🟢 特徴量の作成完了後のデータ件数: {len(df)}件"
    )

    return df