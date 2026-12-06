import json
import pandas as pd

from src.config.sensor_mapping import SENSOR_MAPPING

## データ変換関数
def convert_data(data):
    records = {}
    for item in data:
        data_id = item["id"]
        sensor_name = item["sensor"]
        if sensor_name not in SENSOR_MAPPING:
            continue
        timestamp = item["timestamp"]
        column = SENSOR_MAPPING[sensor_name]["value"]
        id_column = SENSOR_MAPPING[sensor_name]["id"]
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
    df = pd.DataFrame(records.values()) #DataFrame型に変換
    if df.empty:
        print("🔴 有効なセンサーデータがありません")
        return df

    df = df.sort_values("timestamp").reset_index(drop=True)
    return df