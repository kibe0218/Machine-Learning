from src.config.data_range import TRAINDATA_RANGES, TESTDATA_RANGES
from src.config.feature_config import TRAIN_FEATURES
from src.config.train_parameter import TRAIN_PARAMETERS

from src.util.load import load_csv
from src.util.save import save_csv
from src.util.extract_time_range import extract_time_range
from src.util.summarize_result import summarize_results
from src.util.combination import combination_normal

from src.train.main import main as train_main
from src.Inference.main import main as inference_main

FEATURE_FILE = "feature_data.csv"
RESULT_FILE = "result.csv"

def training(train_features, traindata_ranges, testdata_ranges, train_parameters):

    df = load_csv(FEATURE_FILE)

    summary_results = []
    
    for kernel, gamma, nu in train_parameters:

        train_df = extract_time_range(df, traindata_ranges)
        model, scaler = train_main(train_df, train_features, kernel, gamma, nu)

        for name, testdata_range in testdata_ranges.items():
            inference_df = extract_time_range(df, testdata_range)
            result = inference_main(inference_df, train_features, model, scaler)

            summary_df = summarize_results(result, kernel, gamma, nu, name)
            summary_results.append(summary_df)

    summary_results = combination_normal(summary_results)
    save_csv(summary_results, RESULT_FILE, "w")

if __name__ == "__main__":
    training(TRAIN_FEATURES, TRAINDATA_RANGES, TESTDATA_RANGES, TRAIN_PARAMETERS)