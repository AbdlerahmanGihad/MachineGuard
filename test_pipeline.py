
import pandas as pd

from src.prediction import predict_rul

columns = (
    ['unit_id', 'cycle'] +
    [f'operational_setting_{i}' for i in range(1, 4)] +
    [f'sensor_{i}' for i in range(1, 22)]
)

test = pd.read_csv(
    'data/raw/test_FD001.txt',
    sep=r'\s+',
    header=None
)

test = test.iloc[:, :26]
test.columns = columns

results = predict_rul(test)

print(results.head(10))
print("\nTotal engines:", len(results))

