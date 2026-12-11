from src.feature_engineering.create_feature import create_feature
from src.util.save import save_csv

from src.config.feature_config import (RESAMPLE_INTERVAL, FEATURE_CONFIG)

SAVE_FILE = "feature_data.csv"

def main(df, RESAMPLE_INTERVAL, FEATURE_CONFIG):

    df = create_feature(df, RESAMPLE_INTERVAL, FEATURE_CONFIG)

    save_csv(df, SAVE_FILE, "w")

    return df

if __name__ == "__main__":
    main()