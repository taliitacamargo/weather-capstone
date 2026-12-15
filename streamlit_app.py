import os
import sqlite3

import pandas as pd
import plotly.express as px
import streamlit as st

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "weather.db")

st.set_page_config(page_title="World Weather Dashboard", layout="wide")


@st.cache_data
def load_data():
    with sqlite3.connect(DB_PATH) as conn:
        clean = pd.read_sql_query("SELECT * FROM weather_clean", conn)
        raw_count = conn.execute("SELECT COUNT(*) FROM weather_raw").fetchone()[0]
    return clean, raw_count


if not os.path.exists(DB_PATH):
    st.error("weather.db was not found. Run `python3 save_to_database.py` first.")
    st.stop()

df, raw_count = load_data()

st.title("World Weather Dashboard")
st.markdown(
    "Current weather for major cities around the world, scraped from "
    "[timeanddate.com](https://www.timeanddate.com/weather/), cleaned with Pandas "
    "and stored in a SQLite database."
)
st.info(
    "Use the filters in the sidebar to choose countries and narrow the temperature "
    "and wind ranges. Every chart and number on the page updates to match. "
    "Hover over a chart to see the exact values."
)

st.sidebar.header("Filters")

all_countries = sorted(df["Country"].unique())
selected_countries = st.sidebar.multiselect(
    "Countries (leave empty for all)", all_countries
)

min_temp, max_temp = int(df["Temperature"].min()), int(df["Temperature"].max())
temp_range = st.sidebar.slider(
    "Temperature range (°F)", min_temp, max_temp, (min_temp, max_temp)
)

max_wind = int(df["Wind"].max())
wind_limit = st.sidebar.slider("Maximum wind speed (mph)", 0, max_wind, max_wind)

top_n = st.sidebar.slider("Countries shown in the bar chart", 5, 30, 15)

filtered = df[
    df["Temperature"].between(temp_range[0], temp_range[1])
    & (df["Wind"] <= wind_limit)
]
if selected_countries:
    filtered = filtered[filtered["Country"].isin(selected_countries)]

if filtered.empty:
    st.warning("No cities match these filters. Try widening the ranges.")
    st.stop()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Cities", len(filtered))
col2.metric("Countries", filtered["Country"].nunique())
col3.metric("Average temperature", f"{filtered['Temperature'].mean():.1f} °F")
col4.metric("Average wind", f"{filtered['Wind'].mean():.1f} mph")

st.header("Temperature by country")
st.caption(
    "Average temperature of the cities in each country. Sort to see the warmest "
    "or the coldest countries."
)
order = st.radio("Show", ["Warmest", "Coldest"], horizontal=True)
by_country = (
    filtered.groupby("Country")
    .agg(Average_Temperature=("Temperature", "mean"), Cities=("City", "count"))
    .round(1)
    .reset_index()
    .sort_values("Average_Temperature", ascending=(order == "Coldest"))
    .head(top_n)
)
bar = px.bar(
    by_country,
    x="Country",
    y="Average_Temperature",
    color="Average_Temperature",
    color_continuous_scale="RdYlBu_r",
    hover_data=["Cities"],
    labels={"Average_Temperature": "Average temperature (°F)"},
    title=f"{order} {len(by_country)} countries by average temperature",
)
st.plotly_chart(bar, width="stretch")

left, right = st.columns(2)

with left:
    st.header("Temperature vs. wind")
    st.caption("Each dot is one city. Hover to see its name and country.")
    scatter = px.scatter(
        filtered,
        x="Temperature",
        y="Wind",
        color="Temperature",
        color_continuous_scale="RdYlBu_r",
        hover_name="City",
        hover_data=["Country", "Local_Time"],
        labels={"Temperature": "Temperature (°F)", "Wind": "Wind speed (mph)"},
        title="Temperature and wind speed by city",
    )
    st.plotly_chart(scatter, width="stretch")

with right:
    st.header("Temperature distribution")
    st.caption("How many cities fall into each temperature range.")
    bins = st.slider("Number of bins", 5, 30, 15)
    hist = px.histogram(
        filtered,
        x="Temperature",
        nbins=bins,
        labels={"Temperature": "Temperature (°F)"},
        title="Number of cities by temperature",
    )
    hist.update_layout(yaxis_title="Number of cities")
    st.plotly_chart(hist, width="stretch")

st.header("Hottest and coldest cities")
col_hot, col_cold = st.columns(2)
columns = ["City", "Country", "Temperature", "Wind"]
with col_hot:
    st.subheader("Hottest")
    st.dataframe(
        filtered.nlargest(5, "Temperature")[columns], hide_index=True, width="stretch"
    )
with col_cold:
    st.subheader("Coldest")
    st.dataframe(
        filtered.nsmallest(5, "Temperature")[columns], hide_index=True, width="stretch"
    )

with st.expander("Show all filtered data"):
    st.dataframe(filtered, hide_index=True, width="stretch")

with st.expander("About the data"):
    st.markdown(
        f"""
- **Source:** the world weather table on timeanddate.com, collected with Selenium.
- **Raw rows:** {raw_count}. **Rows after cleaning:** {len(df)}.
- **Cleaning:** removed missing values and duplicates, and converted temperature
  (°F) and wind speed (mph) from text to numbers.
- **Storage:** the raw and cleaned data are saved in `weather.db`, in the
  `weather_raw` and `weather_clean` tables.
- The data is a snapshot from the moment it was scraped, not live weather.
"""
    )
