
import pandas as pd


def create_features(df):
    df = df.copy()

    sensor_cols = [
        col for col in df.columns
        if col.startswith('sensor_')
    ]

    for col in sensor_cols:
        df[f'{col}_rolling_mean'] = (
            df.groupby('unit_id')[col]
            .transform(lambda x: x.rolling(window=5, min_periods=1).mean())
        )

        df[f'{col}_rolling_std'] = (
            df.groupby('unit_id')[col]
            .transform(lambda x: x.rolling(window=5, min_periods=2).std())
        )

        df[f'{col}_trend'] = (
            df.groupby('unit_id')[col]
            .diff()
            .fillna(0)
        )

    df = df.fillna(0)

    return df
