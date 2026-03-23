import pandas as pd

def load_and_prepare_data(path):
    df = pd.read_csv(path)

    # Keep only required columns
    df = df[['Review', 'Rating']].dropna()

    # Convert rating → label
    def rating_to_label(r):
        if r >= 4:
            return 2   # positive
        elif r == 3:
            return 1   # neutral
        else:
            return 0   # negative

    df['label'] = df['Rating'].apply(rating_to_label)

    return df