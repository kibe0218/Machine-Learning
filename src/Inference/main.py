from src.Inference.predict import predict_data

SAVE_FILE = "result_data.csv"

def main(df, feature_columns, model, scaler):

    try:
        result = predict_data(df, feature_columns, model, scaler)
    except Exception as e:
        print(f"🔴 判定に失敗しました: {e}")
        raise


    return result
