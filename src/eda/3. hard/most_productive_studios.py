import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

project_root = Path(__file__).parent.parent.parent.parent
file_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'

df = pd.read_parquet(file_path)

most_productive_studios = df.explode('production_companies_parsed').groupby('production_companies_parsed').size().sort_values(ascending=False)
print(most_productive_studios.head())