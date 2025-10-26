import os
import pandas as pd
import requests
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from tqdm import tqdm

# Load environment variables
load_dotenv()

# OMDb API key
OMDB_API_KEY = os.getenv("OMDB_API_KEY")

# MySQL connection
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URI)

# Load MovieLens CSVs
movies_csv = "movies.csv"  # path to movies.csv
ratings_csv = "ratings.csv"  # path to ratings.csv

movies_df = pd.read_csv(movies_csv).head(100)  # take first 100 movies for testing
ratings_df = pd.read_csv(ratings_csv)

# Optional: clean movie titles for OMDb search
movies_df['title_clean'] = movies_df['title'].str.replace(r'\(\d{4}\)', '', regex=True).str.strip()

# Function to fetch OMDb data
def fetch_omdb_data(title):
    response = requests.get(f"http://www.omdbapi.com/?t={title}&apikey={OMDB_API_KEY}")
    data = response.json()
    if data.get('Response') == 'True':
        return {
            "title": data.get("Title"),
            "year": data.get("Year"),
            "rated": data.get("Rated"),
            "released": data.get("Released"),
            "runtime": data.get("Runtime"),
            "genre": data.get("Genre"),
            "director": data.get("Director"),
            "writer": data.get("Writer"),
            "actors": data.get("Actors"),
            "plot": data.get("Plot"),
            "language": data.get("Language"),
            "country": data.get("Country"),
            "awards": data.get("Awards"),
            "imdb_rating": data.get("imdbRating"),
            "imdb_votes": data.get("imdbVotes"),
            "imdb_id": data.get("imdbID"),
            "box_office": data.get("BoxOffice")
        }
    else:
        print(f"⚠️ No data returned from OMDb for: {title}")
        return None

# Enrich movies data
movies_enriched = []
for title in tqdm(movies_df['title_clean'], desc="Fetching OMDb data"):
    data = fetch_omdb_data(title)
    if data:
        movies_enriched.append(data)

movies_enriched_df = pd.DataFrame(movies_enriched)

# Merge OMDb data with original movies.csv to keep movieId
movies_final_df = movies_df.merge(
    movies_enriched_df,
    left_on='title_clean',
    right_on='title',
    how='left'
)

# Drop temporary column
movies_final_df.drop(columns=['title_clean'], inplace=True)

# Load to MySQL
with engine.begin() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))
    movies_final_df.to_sql('movies', conn, if_exists='replace', index=False)
    ratings_df.to_sql('ratings', conn, if_exists='replace', index=False)
    conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))

print("✅ ETL completed successfully! First 100 movies saved to MySQL.")
