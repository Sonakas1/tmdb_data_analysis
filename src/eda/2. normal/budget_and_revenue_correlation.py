import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

project_root = Path(__file__).parent.parent.parent.parent
file_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_parquet(file_path)

plt.figure(figsize=(14,6))
plt.title("2. Budget and revenue correlation")
sns.scatterplot(x=df['budget'], y=df['revenue'])
plt.savefig('D:/python/tmdb_data/images/budget_and_revenue_correlation.png')
plt.show()