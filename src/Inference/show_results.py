def show_results(result):

    normal_count = int(
        (result["prediction"] == 1).sum()
    )
    anomaly_count = int(
        (result["prediction"] == -1).sum()
    )
    total_count = len(result)
    normal_rate = (
        normal_count / total_count * 100
    )
    anomaly_rate = (
        anomaly_count / total_count * 100
    )

    print("\n========== 異常検知結果 ==========")
    print(f"判定データ件数: {total_count}")
    print(
        f"正常判定: {normal_count}件 "
        f"({normal_rate:.2f}%)"
    )
    print(
        f"異常判定: {anomaly_count}件 "
        f"({anomaly_rate:.2f}%)"
    )