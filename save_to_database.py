import sqlite3

import pandas as pd

raw_df = pd.read_csv("weather_raw.csv")
clean_df = pd.read_csv("weather_clean.csv")

print("Before cleaning:", raw_df.shape[0], "rows")
print(raw_df.dtypes)
print("After cleaning:", clean_df.shape[0], "rows")
print(clean_df.dtypes)

# Summary table: one row per country
country_df = (
    clean_df.groupby("Country")
    .agg(
        City_Count=("City", "count"),
        Average_Temperature=("Temperature", "mean"),
        Average_Wind=("Wind", "mean"),
    )
    .round(1)
    .reset_index()
)

conn = None
try:
    with sqlite3.connect("weather.db") as conn:
        raw_df.to_sql("weather_raw", conn, if_exists="replace", index=False)
        clean_df.to_sql("weather_clean", conn, if_exists="replace", index=False)
        country_df.to_sql("country_summary", conn, if_exists="replace", index=False)
        print("Tables created successfully.")

        for table in ["weather_raw", "weather_clean", "country_summary"]:
            count = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            print(f"{table}: {count} rows")

        sql_statement = """SELECT Country, AVG(Temperature) AS Average_Temperature
        FROM weather_clean GROUP BY Country ORDER BY Country"""
        result = pd.read_sql_query(sql_statement, conn)
        print(result)

        sql_statement = """SELECT Country, City_Count, Average_Temperature
        FROM country_summary
        WHERE City_Count > 1
        ORDER BY Average_Temperature DESC"""
        result = pd.read_sql_query(sql_statement, conn)
        print("Countries with more than one city, warmest first:")
        print(result)

except sqlite3.Error as e:
    print(f"A database error occurred: {e}")

if conn is not None:
    conn.close()
