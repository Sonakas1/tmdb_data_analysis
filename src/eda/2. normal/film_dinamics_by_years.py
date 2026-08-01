import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

project_root = Path(__file__).parent.parent.parent.parent
file_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_parquet(file_path)

plt.figure(figsize=(14,6))
plt.title("3. Film dynamics by years")
df['release_date'] = pd.to_datetime(df['release_date'])
df['year'] = df['release_date'].dt.year
d = df['year'].value_counts().reset_index()
print(d.head())
sns.lineplot(data=d, x='year', y='count')
plt.savefig('D:/python/tmdb_data/images/film_dynamics_by_years.png')
plt.show()