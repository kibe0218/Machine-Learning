from src.config.feature_config import FEATURE_COLUMNS
from src.util.save import save_csv
from src.Inference.predict import predict_data
from src.Inference.show_results import show_results

SAVE_FILE = "result_data.csv"

def main(df, model, scaler):

    result = predict_data(df, FEATURE_COLUMNS, model, scaler)
    show_results(result)
    save_csv(result, SAVE_FILE, "w")
    return result
