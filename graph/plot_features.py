import pandas as pd
import matplotlib.pyplot as plt
import math
from src.config.data_range import DATA_RANGES

from pathlib import Path

# 📁 CSVファイルの場所
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "feature_data.csv"

# 📊 CSV読み込み
df = pd.read_csv(CSV_PATH)

# ⏰ 時刻を日時型に変換
df["timestamp"] = pd.to_datetime(df["timestamp"])

# 📊 DATA_RANGESに含まれる期間のデータだけを抽出
extracted_data = []

for start_time, end_time in DATA_RANGES:

    start_time = pd.to_datetime(start_time)
    end_time = pd.to_datetime(end_time)

    range_df = df[
        (df["timestamp"] >= start_time) &
        (df["timestamp"] <= end_time)
    ]

    extracted_data.append(range_df)

# 📊 抽出したデータを結合
df = pd.concat(extracted_data, ignore_index=True)

# ⏰ 時刻順に並び替え
df = df.sort_values("timestamp").reset_index(drop=True)

# 📊 グラフにする特徴量を取得
feature_columns = [
    col for col in df.columns
    if col != "timestamp"
]

# 📊 1ウィンドウあたりのグラフ数
GRAPHS_PER_WINDOW = 4

# 📊 必要なウィンドウ数を計算
window_count = math.ceil(
    len(feature_columns) / GRAPHS_PER_WINDOW
)

# 📈 4つずつグラフを作成
for window_index in range(window_count):

    # 📊 今回表示する特徴量を取得
    start = window_index * GRAPHS_PER_WINDOW
    end = start + GRAPHS_PER_WINDOW

    current_features = feature_columns[start:end]

    # 📐 2列×2行のグラフを作成
    fig, axes = plt.subplots(
        2,
        2,
        figsize=(16, 9),
        sharex=True
    )

    # 📊 2次元配列を1次元に変換
    axes = axes.flatten()

    # 📈 特徴量ごとにグラフを作成
    for ax, column in zip(axes, current_features):

        ax.plot(
            df["timestamp"],
            df[column],
            label=column
        )

        ax.set_title(column)
        ax.set_xlabel("time")
        ax.set_ylabel(column)
        ax.legend()
        ax.grid(True)

    # 🧹 使用しなかったグラフ領域を非表示
    for ax in axes[len(current_features):]:
        ax.set_visible(False)

    # 🎨 ウィンドウのタイトル
    fig.suptitle(
        f"特徴量グラフ ({window_index + 1}/{window_count})",
        fontsize=16
    )

    # 📐 レイアウト調整
    fig.tight_layout()

# 🖥️ すべてのウィンドウを表示
plt.show()