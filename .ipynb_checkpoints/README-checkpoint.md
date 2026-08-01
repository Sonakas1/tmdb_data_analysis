# TMDB Movies Analysis

Анализ данных о 5000 фильмах с Kaggle (TMDB 5000 Movies Dataset).

## Что внутри

- **EDA**: распределения, корреляции, топы
- **SQL**: 10+ аналитических запросов к PostgreSQL
- **Визуализация**: 5+ графиков на matplotlib/seaborn

## Структура проекта

<pre>
tmdb_data/
├── data/
│   ├── raw/           # исходные данные
│   └── processed/     # очищенные данные (CSV + Parquet)
├── src/               # Python-код
│   ├── __init__.py    # Подготовка таблицы к работе с pandas
│   ├── load_to_postgres.py # Загрузка данных в postgres
│   └── eda.py         # Сама работа с библиотеками
├── sql/               # SQL-запросы
│   └── queries/
├── notebooks/         # Jupyter ноутбуки
├── images/            # Графики
└── README.md
</pre>

## Для красивого запуска
jupyter notebook - в bash/terminal  
затем переходим в 

## Результаты анализа

### Главные находки
- Самый популярный жанр: Drama (2299 фильмов)
- Самый высокооценённый: History (6.72)
- Самый прибыльный: Animation ($198 млн средних сборов)

### Графики

#### Средняя оценка
![budget](images/rating_distribution.png)

#### Количество фильмов по годам
![genres](images/film_dynamics_by_years.png)

## Технологии

- Python 3.12, pandas, matplotlib, seaborn
- PostgreSQL 18, SQL
- Jupyter Notebook

