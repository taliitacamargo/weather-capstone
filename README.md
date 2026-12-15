# Weather Capstone

for this project i scraped current weather for cities around the world from timeanddate.com using selenium, cleaned it up with pandas, saved it in a sqlite database, and made a streamlit dashboard to explore it.

## setup

```bash
pip install -r requirements.txt
```

## how to run it

```bash
python3 scrape_weather.py
python3 clean_weather.py
```

`scrape_weather.py` grabs the weather table and saves it to `weather_raw.csv`. `clean_weather.py` gets rid of missing values and duplicates, turns temperature and wind into actual numbers, and saves it as `weather_clean.csv`.

```bash
python3 save_to_database.py
```

this one puts everything in `weather.db` and prints how many rows there were before and after cleaning. it makes 3 tables:

- `weather_raw`: the data exactly how it was scraped
- `weather_clean`: the cleaned data with temperature and wind as numbers
- `country_summary`: one row per country with how many cities it has, avg temperature and avg wind

then it runs a couple sql queries, like avg temperature by country and the warmest countries that have more than one city.

## dashboard

```bash
streamlit run streamlit_app.py
```

then go to http://localhost:8501. the dashboard reads from `weather.db` and has:

- quick numbers at the top: cities, countries, avg temperature, avg wind
- a bar chart of the warmest or coldest countries
- a scatter plot of temperature vs wind for every city
- a histogram of how temperatures are spread out (you can change the number of bins)
- tables with the hottest and coldest cities, plus all the filtered data

you can filter by country, temperature range and max wind speed in the sidebar and everything updates.

heads up: the data is a snapshot from when i scraped it, not live weather.
