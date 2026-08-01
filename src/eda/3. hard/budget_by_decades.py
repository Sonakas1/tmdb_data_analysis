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
budget_by_decades = df.groupby('decades')['budget'].sum().sort_values(ascending=False)
print(budget_by_decades.head())
sns.boxplot(data=df, x='decades', y='budget')
plt.savefig('D:/python/tmdb_data/images/budget_by_decades.png')
plt.show()