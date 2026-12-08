import json
import pandas as pd


## jsonデータをDataFrameに変換する
def convert_data(data, sensor_mapping):

    records = {}

    for item in data:
        data_id = item["id"]
        sensor_name = item["sensor"]
        if sensor_name not in sensor_mapping:
            continue
        timestamp = item["timestamp"]
        column = sensor_mapping[sensor_name]["value"]
        id_column = sensor_mapping[sensor_name]["id"]
        if timestamp not in records:
            records[timestamp] = {
                "timestamp": timestamp,
                "outside_temp": None,
                "inside_temp": None,
                "outside_id": None,
                "inside_id": None
            }
        records[timestamp][column] = item["value"]
        records[timestamp][id_column] = data_id
    
    df = pd.DataFrame(records.values())
    if df.empty:
        print("🔴 有効なセンサーデータがありません")
        return df

    df = df.sort_values("timestamp").reset_index(drop=True)
    return df