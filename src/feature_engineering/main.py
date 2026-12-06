from src.feature_engineering.create_features import create_features
from src.feature_engineering.feature_test import features_test
from src.util.save_csv import save_csv

SAVE_FILE = "features_data.csv"

def main(df):

    df = features_test(df)
    save_csv(df, SAVE_FILE, "w")

if __name__ == "__main__":
    main()