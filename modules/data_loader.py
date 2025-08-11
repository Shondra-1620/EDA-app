import pandas as pd

def load_csv(file):
    """Loads CSV file into a pandas DataFrame."""
    try:
        df = pd.read_csv(file)
        return df
    except Exception as e:
        raise ValueError(f"Error loading CSV file: {e}")
