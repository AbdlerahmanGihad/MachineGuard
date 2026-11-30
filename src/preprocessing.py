
import pandas as pd

CONSTANT_SENSORS = [
    'sensor_1',
    'sensor_5',
    'sensor_10',
    'sensor_16',
    'sensor_18',
    'sensor_19'
]


def remove_constant_sensors(df):
    df = df.drop(columns=CONSTANT_SENSORS, errors='ignore')
    return df
