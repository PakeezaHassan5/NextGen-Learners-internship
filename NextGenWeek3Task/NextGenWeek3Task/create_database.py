import sqlite3
import pandas as pd

applicants = pd.read_csv("applicants.csv")
interns = pd.read_csv("interns.csv")
scores = pd.read_csv("hackathon_scores.csv")

# Create database
conn = sqlite3.connect("nextgen.db")

applicants.to_sql("applicants", conn, if_exists="replace", index=False)
interns.to_sql("interns", conn, if_exists="replace", index=False)
scores.to_sql("hackathon_scores", conn, if_exists="replace", index=False)

conn.close()

print("Database created successfully!")