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
