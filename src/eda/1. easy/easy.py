import pandas as pd
from pathlib import Path

project_root = Path(__file__).parent.parent.parent.parent
file_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_parquet(file_path)

# runtime analyse
print(f'Runtime\'s mean - {df.runtime.mean()}, median - {df.runtime.median()}, maximum - {df.runtime.max()}, minimum - {df.runtime.min()}.')
print(f'Films that are longer than 2 hours: \n{df.loc[df.runtime > 60*2].original_title.head()}\nAnd so on')
print(f'How many films are shorter than 1 hours - {df.loc[df.runtime < 60*1].original_title.count()}')

print(f'\nThe most spoken films: \n{df.groupby('title')['vote_count'].sum().sort_values(ascending=False).rename_axis(None).head()}')