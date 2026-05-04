import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    df = df.drop_duplicates()

    df['director'] = df['director'].fillna('Unknown')

    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year

    df['country'] = df['country'].fillna('Unknown')

    return df

def save_data(df, path):
    df.to_csv(path, index=False)