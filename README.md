# Weather Capstone

This project uses Selenium to collect weather data from Time and Date and Pandas to clean and organize the data.

## Setup

```bash
pip install -r requirements.txt
```

## Run the project

```bash
python3 scrape_weather.py
python3 clean_weather.py
```

The first script collects weather data and saves it to a CSV file. The second script cleans the data, removes duplicates and invalid values, and calculates the average temperature by country.

```bash
python3 save_to_database.py
```

The third script saves the data into a SQLite database (`weather.db`) and prints the row counts before and after cleaning. It creates three tables:

- `weather_raw`: the scraped data as collected
- `weather_clean`: the cleaned data, with numeric temperature and wind
- `country_summary`: one row per country with its city count, average temperature and average wind

It then uses SQL to show the average temperature by country and the warmest countries that have more than one city.
