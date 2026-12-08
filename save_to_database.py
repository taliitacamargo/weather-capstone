import sqlite3

import pandas as pd

# Load the raw and cleaned data
raw_df = pd.read_csv("weather_raw.csv")
clean_df = pd.read_csv("weather_clean.csv")

conn = None
try:
    with sqlite3.connect("weather.db") as conn:
        # Save each CSV file into its own table
        raw_df.to_sql("weather_raw", conn, if_exists="replace", index=False)
        clean_df.to_sql("weather_clean", conn, if_exists="replace", index=False)
        print("Tables created successfully.")

        # Check the data in the database
        result = pd.read_sql_query("SELECT * FROM weather_clean", conn)
        print(result.head())

        # Average temperature by country, calculated with SQL
        sql_statement = """SELECT Country, AVG(Temperature) AS Average_Temperature
        FROM weather_clean GROUP BY Country ORDER BY Country"""
        result = pd.read_sql_query(sql_statement, conn)
        print(result)

except sqlite3.Error as e:
    print(f"A database error occurred: {e}")

if conn is not None:
    conn.close()
