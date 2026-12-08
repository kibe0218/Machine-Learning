from src.feature_engineering.create_feature import create_feature
from src.util.save_csv import save_csv

from project.src.config.feature_config import (RESAMPLE_INTERVAL, FEATURE_CONFIG)

SAVE_FILE = "features_data.csv"

def main(df):

    df = create_feature(df, RESAMPLE_INTERVAL, FEATURE_CONFIG)
    save_csv(df, SAVE_FILE, "w")

if __name__ == "__main__":
    main()