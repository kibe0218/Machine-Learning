from src.feature_engineering.create_feature import create_feature


def main(df, RESAMPLE_INTERVAL, FEATURE_CONFIG):

    try:
        df = create_feature(df, RESAMPLE_INTERVAL, FEATURE_CONFIG)
    except Exception as e:
        print(f"🔴 特徴量作成に失敗しました: {e}")
        return None

    return df

if __name__ == "__main__":
    main()