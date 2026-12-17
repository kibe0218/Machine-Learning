import pandas as pd

def combination_timestamp(datasets):

    combined_df = pd.concat(datasets, ignore_index=True)
    combined_df = combined_df.sort_values("timestamp").reset_index(drop=True)

    return combined_df

def combination_normal(datasets):

    combined_df = pd.concat(datasets, ignore_index=True)

    return combined_df