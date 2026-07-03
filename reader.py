import pandas as pd


def load_profiles(csv_path):

    df = pd.read_csv(csv_path)

    return df["linkedin_url"].tolist()