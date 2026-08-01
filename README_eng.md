# TMDB Movies Analysis

Analysis of 5,000 movies from the Kaggle dataset (TMDB 5000 Movies Dataset).

## What's Inside

- **EDA**: distributions, correlations, top lists
- **SQL**: 10+ analytical queries for PostgreSQL
- **Visualization**: 5+ charts using matplotlib/seaborn

## Project Structure

<pre>
tmdb_data/
├── data/
│   ├── raw/           # raw data
│   └── processed/     # cleaned data (CSV + Parquet)
├── src/               # Python code
│   ├── __init__.py    # Data preparation with pandas
│   ├── load_to_postgres.py # Load data to PostgreSQL
│   └── eda.py         # Main analysis with libraries
├── sql/               # SQL queries
│   └── queries/
├── notebooks/         # Jupyter notebooks
├── images/            # Charts and graphs
└── README.md
</pre>

## Analysis Results

### Key Findings
- Most popular genre: Drama (2,299 movies)
- Highest rated genre: History (6.72)
- Most profitable genre: Animation ($198 million average revenue)

### Charts

#### Rating Distribution
![budget](images/rating_distribution.png)

#### Number of Films by Year
![genres](images/film_dynamics_by_years.png)

## Technologies

- Python 3.12, pandas, matplotlib, seaborn
- PostgreSQL 18, SQL
- Jupyter Notebook