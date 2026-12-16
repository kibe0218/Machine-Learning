import pandas as pd

def extract_time_range(df, data_ranges):

    extracted_data = []

    for start_time, end_time in data_ranges:

        start_time = pd.Timestamp(start_time)
        end_time = pd.Timestamp(end_time)

        range_df = df[
            (df["timestamp"] >= start_time) &
            (df["timestamp"] <= end_time)
        ].copy()


        extracted_data.append(range_df)

    result_df = pd.concat(extracted_data, ignore_index=True)

    return result_df