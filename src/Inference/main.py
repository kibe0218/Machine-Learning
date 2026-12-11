from src.util.save import save_csv
from src.Inference.predict import predict_data
from src.Inference.show_results import show_results

SAVE_FILE = "result_data.csv"

def main(df, train_features, model, scaler):

    try:
        result = predict_data(df, train_features, model, scaler)
    except Exception as e:
        print(f"🔴 判定に失敗しました: {e}")
        raise

    show_results(result)
    
    return result
