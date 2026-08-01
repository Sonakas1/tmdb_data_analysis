import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

project_root = Path(__file__).parent.parent.parent.parent
file_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_parquet(file_path)

sns.scatterplot(x=df['popularity'], y=df['vote_average'], hue=df['status'])
plt.savefig('D:/python/tmdb_data/images/popularity_and_rating_correlation.png')
plt.show()