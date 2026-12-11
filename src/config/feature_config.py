import pandas as pd


RESAMPLE_INTERVAL = "10s"

ELAPSED_SECONDS = pd.Timedelta(RESAMPLE_INTERVAL).total_seconds()

FEATURE_CONFIG = {
    
    # 🌡️ 温度に関する特徴量
    "temp_diff": lambda df: df["outside_temp"] - df["inside_temp"],
    "temp_diff_abs": lambda df: df["temp_diff"].abs(),
    "temp_ratio": lambda df: df["outside_temp"] / df["inside_temp"],
    "inside_temp_squared": lambda df: df["inside_temp"] ** 2,
    "outside_temp_squared": lambda df: df["outside_temp"] ** 2,

    # 📈 変化率
    "outside_rate": lambda df: df["outside_temp"].diff() / ELAPSED_SECONDS,
    "inside_rate": lambda df: df["inside_temp"].diff() / ELAPSED_SECONDS,
    "temp_diff_rate": lambda df: df["temp_diff"].diff() / ELAPSED_SECONDS,

    # 📈 変化率の絶対値
    "inside_rate_abs": lambda df: df["inside_rate"].abs(),
    "outside_rate_abs": lambda df: df["outside_rate"].abs(),

    # 📈 加速度
    "outside_acceleration": lambda df: df["outside_rate"].diff() / ELAPSED_SECONDS,
    "inside_acceleration": lambda df: df["inside_rate"].diff() / ELAPSED_SECONDS,
    "temp_diff_acceleration": lambda df: df["temp_diff_rate"].diff() / ELAPSED_SECONDS,

    # 📊 移動標準偏差
    "inside_std_30m": lambda df: df["inside_temp"].rolling(window=180).std(),
    "inside_std_60m": lambda df: df["inside_temp"].rolling(window=360).std(),
}

TRAIN_FEATURES = list(FEATURE_CONFIG.keys())

