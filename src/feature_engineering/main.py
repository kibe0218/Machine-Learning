from src.feature_engineering.create_feature import create_feature
from project.src.util.save import save_csv

from project.src.config.feature_config import (RESAMPLE_INTERVAL, FEATURE_CONFIG)

SAVE_FILE = "feature_data.csv"

def main(df):

    df = create_feature(df, RESAMPLE_INTERVAL, FEATURE_CONFIG)
    save_csv(df, SAVE_FILE, "w")

if __name__ == "__main__":
    main()