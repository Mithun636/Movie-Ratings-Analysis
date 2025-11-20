import pandas as pd
import matplotlib.pyplot as plt
import os

# Load CSV (path is from scripts folder → go one level back → into data/)
df = pd.read_csv("../data/movies.csv")

# --- TOP 5 MOVIES (avg rating by title) ---
top_movies = (
    df.groupby("title")["rating"]
    .mean()
    .sort_values(ascending=False)
    .head(5)
)

print("\nTop 5 Movies (Average Rating):")
print(top_movies)

# --- AVERAGE RATING BY GENRE ---
genre_rating = (
    df.groupby("genre")["rating"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage Rating by Genre:")
print(genre_rating)

# --- CREATE EXPORTS FOLDER ---
os.makedirs("../exports", exist_ok=True)

# --- PLOT TOP 5 MOVIES ---
plt.figure(figsize=(8,5))
top_movies.plot(kind="bar")
plt.title("Top 5 Movies (Average Rating)")
plt.xlabel("Movie Title")
plt.ylabel("Average Rating")
plt.tight_layout()
plt.savefig("../exports/top_movies.png")

print("\nChart saved to: exports/top_movies.png")
