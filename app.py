import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------------
# Page Config
# -----------------------------------
st.set_page_config(
    page_title="Netflix Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Netflix Analytics Dashboard")
st.markdown("Analyze Netflix Movies and TV Shows")

# -----------------------------------
# Load Dataset
# -----------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("netflix_titles.csv")
    return df

df = load_data()

# -----------------------------------
# Data Cleaning
# -----------------------------------
df.drop_duplicates(inplace=True)

df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

# -----------------------------------
# Sidebar Filters
# -----------------------------------
st.sidebar.header("Filters")

selected_type = st.sidebar.multiselect(
    "Content Type",
    options=df["type"].unique(),
    default=df["type"].unique()
)

selected_country = st.sidebar.multiselect(
    "Country",
    options=sorted(df["country"].unique())
)

# -----------------------------------
# Apply Filters
# -----------------------------------
filtered_df = df[df["type"].isin(selected_type)]

if selected_country:
    filtered_df = filtered_df[
        filtered_df["country"].isin(selected_country)
    ]

# Handle Empty Data
if filtered_df.empty:
    st.warning(
        "No records found. Please change filters."
    )
    st.stop()

# -----------------------------------
# Dataset Overview
# -----------------------------------
st.subheader("📊 Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Rows", filtered_df.shape[0])
col2.metric("Columns", filtered_df.shape[1])
col3.metric(
    "Missing Values",
    int(filtered_df.isnull().sum().sum())
)

st.dataframe(filtered_df.head())

# -----------------------------------
# KPI Section
# -----------------------------------
st.subheader("📌 Key Metrics")

movies = filtered_df[
    filtered_df["type"] == "Movie"
].shape[0]

tvshows = filtered_df[
    filtered_df["type"] == "TV Show"
].shape[0]

top_country = (
    filtered_df["country"]
    .value_counts()
    .idxmax()
)

latest_year = int(
    filtered_df["release_year"].max()
)

k1, k2, k3, k4 = st.columns(4)

k1.metric("Movies", movies)
k2.metric("TV Shows", tvshows)
k3.metric("Top Country", top_country)
k4.metric("Latest Release", latest_year)

# -----------------------------------
# Visualization 1
# -----------------------------------
st.subheader("1️⃣ Movies vs TV Shows")

fig1 = px.pie(
    filtered_df,
    names="type",
    title="Content Distribution"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# -----------------------------------
# Visualization 2
# -----------------------------------
st.subheader("2️⃣ Top Countries")

country_counts = (
    filtered_df["country"]
    .value_counts()
    .head(10)
)

fig2 = px.bar(
    x=country_counts.index,
    y=country_counts.values,
    labels={
        "x": "Country",
        "y": "Count"
    },
    title="Top 10 Countries"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# -----------------------------------
# Visualization 3
# -----------------------------------
st.subheader("3️⃣ Release Trend")

year_data = (
    filtered_df.groupby("release_year")
    .size()
    .reset_index(name="count")
)

fig3 = px.line(
    year_data,
    x="release_year",
    y="count",
    markers=True,
    title="Content Released Over Years"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# -----------------------------------
# Visualization 4
# -----------------------------------
st.subheader("4️⃣ Ratings Distribution")

fig4 = px.histogram(
    filtered_df,
    x="rating",
    title="Ratings Distribution"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# -----------------------------------
# Visualization 5
# -----------------------------------
st.subheader("5️⃣ Top Genres")

genre_series = (
    filtered_df["listed_in"]
    .dropna()
    .str.split(", ")
    .explode()
)

top_genres = genre_series.value_counts().head(10)

fig5 = px.bar(
    x=top_genres.values,
    y=top_genres.index,
    orientation="h",
    labels={
        "x": "Count",
        "y": "Genre"
    },
    title="Top 10 Genres"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

# -----------------------------------
# Raw Data
# -----------------------------------
st.subheader("📄 Dataset Preview")

st.dataframe(filtered_df)
