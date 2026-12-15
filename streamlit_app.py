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

st.header("Summary")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Cities", len(filtered_df))
with col2:
    st.metric("Average Temperature", round(filtered_df["Temperature"].mean(), 1))
with col3:
    st.metric("Average Wind", round(filtered_df["Wind"].mean(), 1))

st.header("Average Temperature by Country")
avg_temp = filtered_df.groupby("Country")["Temperature"].mean().reset_index()
avg_temp = avg_temp.sort_values("Temperature", ascending=False).head(15)
bar_chart = px.bar(avg_temp, x="Country", y="Temperature",
                   title="Warmest Countries (Average Temperature)")
st.plotly_chart(bar_chart)

st.header("Temperature vs. Wind")
scatter = px.scatter(filtered_df, x="Temperature", y="Wind", color="Country",
                     hover_data=["City"], title="Temperature vs. Wind by City")
st.plotly_chart(scatter)

st.header("Temperature Distribution")
histogram = px.histogram(filtered_df, x="Temperature", nbins=15,
                         title="Number of Cities by Temperature")
st.plotly_chart(histogram)

with st.expander("Show data"):
    st.write(filtered_df)
