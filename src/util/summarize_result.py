import pandas as pd

def summarize_results(result, kernel, gamma, nu, name):

    normal_count = int((result["prediction"] == 1).sum())
    anomaly_count = int((result["prediction"] == -1).sum())

    total_count = len(result)

    normal_rate = normal_count / total_count * 100
    anomaly_rate = anomaly_count / total_count * 100

    print(f"\n========== kernel:{kernel},gamma:{gamma},nu:{nu} ==========")
    print(f"判定データ件数: {total_count}")
    print(f"正常判定: {normal_count}件 ({normal_rate:.2f}%)")
    print(f"異常判定: {anomaly_count}件 ({anomaly_rate:.2f}%)")
    df = pd.DataFrame([{
        "name": name,
        "kernel": kernel,
        "gamma": gamma,
        "nu": nu,
        "total_count": total_count,
        "normal_count": normal_count,
        "anomaly_count": anomaly_count,
        "normal_rate": normal_rate,
        "anomaly_rate": anomaly_rate,
        
    }])

    return df