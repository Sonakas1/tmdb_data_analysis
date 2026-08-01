import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

project_root = Path(__file__).parent.parent.parent.parent
file_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_parquet(file_path)

plt.figure(figsize=(14,6))
plt.title("1. Rating distribution histogram")
sns.histplot(df['vote_average'])
plt.savefig('D:/python/tmdb_data/images/rating_distribution.png')
plt.show()