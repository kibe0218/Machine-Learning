import pandas as pd

def combination(datasets):

    combined_df = pd.concat(datasets, ignore_index=True)
    combined_df = combined_df.sort_values("timestamp").reset_index(drop=True)

    return combined_df
