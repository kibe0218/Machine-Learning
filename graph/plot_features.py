import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

# 📁 CSVファイルの場所
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "features_data.csv"

# 📊 CSV読み込み
df = pd.read_csv(CSV_PATH)

# ⏰ 時刻を日時型に変換
df["timestamp"] = pd.to_datetime(df["timestamp"])

# 📊 グラフにする特徴量を取得
feature_columns = [
    col for col in df.columns
    if col != "timestamp"
]

# 📈 グラフの数だけ縦に並べる
fig, axes = plt.subplots(
    len(feature_columns),
    1,
    figsize=(14, 4 * len(feature_columns))
)

# 特徴量が1つだけの場合にも対応
if len(feature_columns) == 1:
    axes = [axes]

# 📈 特徴量ごとにグラフを作成
for ax, column in zip(axes, feature_columns):

    ax.plot(
        df["timestamp"],
        df[column],
        label=column
    )

    ax.set_title(column)
    ax.set_xlabel("Timestamp")
    ax.set_ylabel(column)
    ax.legend()
    ax.grid(True)

# 📐 レイアウト調整
plt.tight_layout()

# 🖥️ グラフ表示
plt.show()