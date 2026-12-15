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

## Dashboard

```bash
streamlit run streamlit_app.py
```

Then open http://localhost:8501. The dashboard reads the cleaned data from `weather.db` and shows:

- Summary numbers: city count, country count, average temperature and average wind
- A bar chart of the warmest or coldest countries by average temperature
- A scatter plot of temperature vs. wind speed for each city
- A histogram of the temperature distribution, with an adjustable number of bins
- Tables of the hottest and coldest cities, plus the full filtered data

Use the sidebar to filter by country, temperature range and maximum wind speed. Every chart and number updates to match the filters.
