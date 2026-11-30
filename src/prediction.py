
import joblib
import pandas as pd

from pathlib import Path
from .preprocessing import remove_constant_sensors
from .feature_engineering import create_features

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / 'models' / 'best_tuned_capped.pkl'
FEATURES_PATH = BASE_DIR / 'models' / 'features.pkl'


def load_model():
    model = joblib.load(MODEL_PATH)
    features = joblib.load(FEATURES_PATH)

    return model, features


def predict_rul(df):
    df = df.copy()

    df = df.sort_values(['unit_id', 'cycle'])

    df = remove_constant_sensors(df)

    df = create_features(df)

    model, features = load_model()

    last_readings = (
        df.groupby('unit_id')
        .tail(1)
        .sort_values('unit_id')
    )

    X = last_readings[features]

    predictions = model.predict(X)

    results = pd.DataFrame({
        'unit_id': last_readings['unit_id'].values,
        'Predicted_RUL': predictions
    })

    return results
