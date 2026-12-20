
import pandas as pd


RESAMPLE_INTERVAL = "10s"

ELAPSED_SECONDS = pd.Timedelta(RESAMPLE_INTERVAL).total_seconds()

# 📊 10秒間隔の場合のウィンドウ数
WINDOW_5M = 30
WINDOW_10M = 60
WINDOW_30M = 180
WINDOW_60M = 360


FEATURE_CONFIG = {

    # 🌡️ 温度に関する特徴量
    "temp_diff": lambda df: df["outside_temp"] - df["inside_temp"],
    "temp_diff_abs": lambda df: df["temp_diff"].abs(),
    "temp_ratio": lambda df: df["outside_temp"] / df["inside_temp"],

    "inside_temp_squared": lambda df: df["inside_temp"] ** 2,
    "outside_temp_squared": lambda df: df["outside_temp"] ** 2,

    # 📈 温度変化率
    "outside_rate": lambda df: df["outside_temp"].diff() / ELAPSED_SECONDS,
    "inside_rate": lambda df: df["inside_temp"].diff() / ELAPSED_SECONDS,
    "temp_diff_rate": lambda df: df["temp_diff"].diff() / ELAPSED_SECONDS,

    # 📈 温度変化率の絶対値
    "inside_rate_abs": lambda df: df["inside_rate"].abs(),
    "outside_rate_abs": lambda df: df["outside_rate"].abs(),

    # 🔥 加熱・冷却方向の変化率
    "inside_heating_rate": lambda df: df["inside_rate"].clip(lower=0),
    "inside_cooling_rate": lambda df: -df["inside_rate"].clip(upper=0),

    # 📈 加速度
    "outside_acceleration": lambda df: df["outside_rate"].diff() / ELAPSED_SECONDS,
    "inside_acceleration": lambda df: df["inside_rate"].diff() / ELAPSED_SECONDS,
    "temp_diff_acceleration": lambda df: df["temp_diff_rate"].diff() / ELAPSED_SECONDS,

    # 📊 短時間の温度変動
    "inside_std_5m": lambda df: df["inside_temp"].rolling(WINDOW_5M).std(),
    "inside_std_10m": lambda df: df["inside_temp"].rolling(WINDOW_10M).std(),

    "inside_range_5m": lambda df: (
        df["inside_temp"].rolling(WINDOW_5M).max()
        - df["inside_temp"].rolling(WINDOW_5M).min()
    ),

    "inside_range_10m": lambda df: (
        df["inside_temp"].rolling(WINDOW_10M).max()
        - df["inside_temp"].rolling(WINDOW_10M).min()
    ),

    # 📊 長時間の温度変動
    "inside_std_30m": lambda df: df["inside_temp"].rolling(WINDOW_30M).std(),
    "inside_std_60m": lambda df: df["inside_temp"].rolling(WINDOW_60M).std(),

    # 📊 温度変化率の平均
    "inside_rate_mean_5m": lambda df: df["inside_rate"].rolling(WINDOW_5M).mean(),
    "inside_rate_mean_10m": lambda df: df["inside_rate"].rolling(WINDOW_10M).mean(),

    # 📊 温度差の変動
    "temp_diff_std_30m": lambda df: df["temp_diff"].rolling(WINDOW_30M).std(),
    "temp_diff_std_60m": lambda df: df["temp_diff"].rolling(WINDOW_60M).std(),

    # 🔗 外気温と庫内温度の相関
    "temp_correlation_30m": lambda df: (
        df["outside_temp"].rolling(WINDOW_30M).corr(df["inside_temp"])
    ),
}

TRAIN_FEATURES = [
    "inside_heating_rate", 
    "inside_acceleration",
    "inside_std_5m",
    "inside_std_10m",
    "inside_std_30m",
    "inside_std_60m",
    "inside_range_5m",
    "inside_range_10m", 
    "inside_rate_mean_5m",
    "inside_rate_mean_10m"
]
