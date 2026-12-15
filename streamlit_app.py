import sqlite3

import pandas as pd
import plotly.express as px
import streamlit as st

conn = sqlite3.connect("weather.db")
df = pd.read_sql_query("SELECT * FROM weather_clean", conn)
conn.close()

st.title("World Weather Dashboard")
st.write("Current weather for cities around the world, scraped from timeanddate.com.")
st.write("Use the sidebar to filter the data. The charts update when you change the filters.")

st.sidebar.header("Filters")
countries = st.sidebar.multiselect("Countries", sorted(df["Country"].unique()))
min_temp = st.sidebar.slider("Minimum temperature (°F)", 0, 100, 0)
max_temp = st.sidebar.slider("Maximum temperature (°F)", 0, 100, 100)
max_wind = st.sidebar.slider("Maximum wind (mph)", 0, 50, 50)

filtered_df = df[(df["Temperature"] >= min_temp) & (df["Temperature"] <= max_temp)]
filtered_df = filtered_df[filtered_df["Wind"] <= max_wind]
if countries:
    filtered_df = filtered_df[filtered_df["Country"].isin(countries)]

if len(filtered_df) == 0:
    st.write("No cities match these filters. Try changing them in the sidebar.")
else:
    st.header("Summary")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Number of Cities", len(filtered_df))
    with col2:
        st.metric("Number of Countries", filtered_df["Country"].nunique())
    with col3:
        st.metric("Average Temperature (°F)", round(filtered_df["Temperature"].mean(), 1))
    with col4:
        st.metric("Average Wind (mph)", round(filtered_df["Wind"].mean(), 1))
    if countries:
        st.write("Cities in the selected countries: " + ", ".join(filtered_df["City"]))

    st.header("Average Temperature by Country")
    st.write("The 15 warmest countries, based on the average temperature of their cities.")
    avg_temp = filtered_df.groupby("Country")["Temperature"].mean().reset_index()
    avg_temp = avg_temp.sort_values("Temperature", ascending=False).head(15)
    bar_chart = px.bar(avg_temp, x="Country", y="Temperature",
                       title="Warmest Countries (Average Temperature)",
                       labels={"Temperature": "Average Temperature (°F)"})
    st.plotly_chart(bar_chart)

    st.header("Temperature vs. Wind")
    st.write("Each dot is a city. Hover over a dot to see the city and its country.")
    scatter = px.scatter(filtered_df, x="Temperature", y="Wind",
                         hover_data=["City", "Country"], title="Temperature vs. Wind for Each City",
                         labels={"Temperature": "Temperature (°F)", "Wind": "Wind (mph)"})
    st.plotly_chart(scatter)

    st.header("Temperature Distribution")
    st.write("How many cities fall into each temperature range.")
    histogram = px.histogram(filtered_df, x="Temperature", nbins=15,
                             title="Number of Cities by Temperature",
                             labels={"Temperature": "Temperature (°F)"})
    st.plotly_chart(histogram)

    with st.expander("Show data"):
        st.write(filtered_df)
