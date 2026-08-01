import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

project_root = Path(__file__).parent.parent.parent.parent
file_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_parquet(file_path)

df['release_date'] = pd.to_datetime(df['release_date'])
df['year'] = df['release_date'].dt.year
df['decades'] = (df['year']//10)*10
genres_by_decades = df.explode('genres_parsed').groupby(['decades', 'genres_parsed'])['revenue'].max().sort_values(ascending=False)
print(genres_by_decades.head())
genres_by_decades_2 = df.explode('genres_parsed').pivot_table(index='decades',columns='genres_parsed',values='revenue', aggfunc='max')
print(genres_by_decades_2)
sns.heatmap(data=genres_by_decades_2, annot=True)
plt.savefig('D:/python/tmdb_data/images/genres_by_decades.png')
plt.show()