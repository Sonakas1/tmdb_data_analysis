import pandas as pd
from sqlalchemy import create_engine, text
from pathlib import Path
import json


def drop_all_tables(engine):
    tables = [
        'movie_keywords', 'movie_spoken_languages', 'movie_countries',
        'movie_companies', 'movie_genres', 'spoken_languages',
        'keywords', 'production_countries', 'production_companies',
        'genres', 'movies'
    ]
    with engine.connect() as conn:
        for table in tables:
            conn.execute(text(f"DROP TABLE IF EXISTS {table} CASCADE;"))
        conn.commit()
    print("🗑 Все таблицы удалены")

def load_to_postgres():
    engine = create_engine('postgresql://postgres:1234@localhost/tmdb_db')

    project_root = Path(__file__).parent.parent
    parquet_path = project_root / 'data' / 'processed' / 'tmdb_5000_movies_clean.parquet'
    df = pd.read_parquet(parquet_path)

    drop_all_tables(engine)

    movies_df = df[['id', 'title', 'overview', 'tagline', 'release_date', 'budget', 'revenue',
                    'runtime', 'vote_average', 'vote_count', 'popularity', 'status', 'original_language',
                    'original_title']]
    movies_df.to_sql('movies', engine, if_exists='replace', index=False)

# 1.--------------------------------------------------------------------------------------------------------------------

    genres_set = set()
    for genres_json in df['genres']:
        if pd.notna(genres_json):
            genres_list = json.loads(genres_json)
            for g in genres_list:
                genres_set.add((g['id'], g['name']))

    genres_df = pd.DataFrame(list(genres_set), columns=['id', 'name'])
    genres_df.to_sql('genres', engine, if_exists='replace', index=False)

    movie_genres = []
    for _, row in df.iterrows():
        if pd.notna(row['genres']):
            for g in json.loads(row['genres']):
                movie_genres.append({
                    'movie_id': row['id'],
                    'genre_id': g['id']
                })

    mg_df = pd.DataFrame(movie_genres)
    mg_df.to_sql('movie_genres', engine, if_exists='replace', index=False)

# 2.--------------------------------------------------------------------------------------------------------------------

    production_companies_set = set()
    for genres_json in df['production_companies']:
        if pd.notna(genres_json):
            genres_list = json.loads(genres_json)
            for c in genres_list:
                production_companies_set.add((c['id'], c['name']))

    companies_df = pd.DataFrame(list(production_companies_set), columns=['id', 'name'])
    companies_df.to_sql('production_companies', engine, if_exists='replace', index=False)

    movie_companies = []
    for _, row in df.iterrows():
        if pd.notna(row['production_companies']):
            for c in json.loads(row['production_companies']):
                movie_companies.append({
                    'movie_id': row['id'],
                    'companies_id': c['id']
                })

    mcom_df = pd.DataFrame(movie_companies)
    mcom_df.to_sql('movie_companies', engine, if_exists='replace', index=False)

# 3.--------------------------------------------------------------------------------------------------------------------

    production_countries_set = set()
    for genres_json in df['production_countries']:
        if pd.notna(genres_json):
            genres_list = json.loads(genres_json)
            for countries in genres_list:
                production_countries_set.add((countries['iso_3166_1'], countries['name']))

    countries_df = pd.DataFrame(list(production_countries_set), columns=['iso_3166_1', 'name'])
    countries_df.to_sql('production_countries', engine, if_exists='replace', index=False)

    movie_countries = []
    for _, row in df.iterrows():
        if pd.notna(row['production_countries']):
            for countries in json.loads(row['production_countries']):
                movie_countries.append({
                    'movie_id': row['id'],
                    'countries_id': countries['iso_3166_1']
                })

    mcountries_df = pd.DataFrame(movie_countries)
    mcountries_df.to_sql('movie_countries', engine, if_exists='replace', index=False)

# 4.--------------------------------------------------------------------------------------------------------------------

    keywords_set = set()
    for keywords_json in df['keywords']:
        if pd.notna(keywords_json):
            keywords_list = json.loads(keywords_json)
            for k in keywords_list:
                keywords_set.add((k['id'], k['name']))

    keywords_df = pd.DataFrame(list(keywords_set), columns=['id', 'name'])
    keywords_df.to_sql('keywords', engine, if_exists='replace', index=False)

    movie_keywords = []
    for _, row in df.iterrows():
        if pd.notna(row['keywords']):
            for k in json.loads(row['keywords']):
                movie_keywords.append({
                    'movie_id': row['id'],
                    'keywords_id': k['id']
                })

    mk_df = pd.DataFrame(movie_keywords)
    mk_df.to_sql('movie_keywords', engine, if_exists='replace', index=False)

# 5.--------------------------------------------------------------------------------------------------------------------

    spoken_languages_set = set()
    for spoken_languages_json in df['spoken_languages']:
        if pd.notna(spoken_languages_json):
            spoken_languages_list = json.loads(spoken_languages_json)
            for countries in spoken_languages_list:
                spoken_languages_set.add((countries['iso_639_1'], countries['name']))

    spoken_languages_df = pd.DataFrame(list(spoken_languages_set), columns=['iso_3166_1', 'name'])
    spoken_languages_df.to_sql('spoken_languages', engine, if_exists='replace', index=False)

    movie_spoken_languages = []
    for _, row in df.iterrows():
        if pd.notna(row['spoken_languages']):
            for countries in json.loads(row['spoken_languages']):
                movie_spoken_languages.append({
                    'movie_id': row['id'],
                    'spoken_languages_id': countries['iso_639_1']
                })

    mspoken_languages_df = pd.DataFrame(movie_spoken_languages)
    mspoken_languages_df.to_sql('movie_spoken_languages', engine, if_exists='replace', index=False)

    print(f"✅ Загружено: {len(movies_df)} фильмов, {len(genres_df)} жанров, {len(mg_df)} связей")


if __name__ == "__main__":
    load_to_postgres()