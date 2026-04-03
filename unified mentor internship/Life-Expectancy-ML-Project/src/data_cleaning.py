# src/data_cleaning.py

import pandas as pd
from sklearn.preprocessing import LabelEncoder


def load_data(path):
    return pd.read_csv(path)


def clean_data(df):
    # Remove duplicates
    df = df.drop_duplicates()

    # Fill missing values
    df = df.fillna(df.mean(numeric_only=True))

    return df


def encode_features(df):
    le = LabelEncoder()

    df['Status'] = le.fit_transform(df['Status'])
    df['Country'] = le.fit_transform(df['Country'])

    return df