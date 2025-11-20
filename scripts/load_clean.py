import pandas as pd
from sqlalchemy import create_engine
import os

# path to database
db_path = "../db/movies.db"

# remove old database if exists
if os.path.exists(db_path):
    os.remove(db_path)

# read CSV
df = pd.read_csv("../data/movies.csv")

# create database
engine = create_engine(f"sqlite:///{db_path}")

# load into SQLite
df.to_sql("movies", engine, index=False, if_exists="replace")

print("Database loaded successfully!")
print("Rows inserted:", len(df))

