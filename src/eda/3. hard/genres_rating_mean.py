import pandas as pd
from pathlib import Path

project_root = Path(__file__).parent.parent.parent.parent
file_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_parquet(file_path)

genres_rating_mean = df.explode('genres_parsed').groupby('genres_parsed')['vote_average'].mean().sort_values(ascending=False)
print(genres_rating_mean.head())