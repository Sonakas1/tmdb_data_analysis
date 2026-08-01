import pandas as pd
import json
from pathlib import Path
import pyarrow

project_root = Path(__file__).parent.parent
file_path = project_root / 'data' / 'raw' / 'tmdb_5000_movies.csv'
output_path_csv = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.csv'
output_path_parquet = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_csv(file_path)

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
print(df.head())
df = df.dropna(subset=['release_date'])
df['overview'] = df['overview'].fillna('There is no overview')
df['tagline'] = df['tagline'].fillna('There is no tagline')

def fa(g):
    if pd.isna(g):
        return []
    try:
        g1 = json.loads(g)
        return [ga['name'] for ga in g1]
    except:
        return []
df['genres_parsed'] = df['genres'].apply(fa)
df['production_companies_parsed'] = df['production_companies'].apply(fa)
print(df.head())

df.to_csv(output_path_csv, index=False)
df.to_parquet(output_path_parquet, index=False)