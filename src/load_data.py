import pandas as pd
def load_data(file_path):
    """
    Load the Loan dataset.
    """
    df = pd.read_csv(file_path)
    return df