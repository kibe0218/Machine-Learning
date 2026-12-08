from pathlib import Path


# ルートディレクトリ
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# ルートディレクトリ直下
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR /  "model"

# data
STATE_FILE = DATA_DIR / "last_id.json"

# model
