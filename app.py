import streamlit as st
import pandas as pd
import plotly.express as px


st.title("🏏 IPL AI Dashboard")

# Load Dataset
df = pd.read_csv("IPL.csv.csv")


st.header("Dataset Overview")

st.write("""
The IPL Matches Dataset contains match records from IPL seasons 2008 to 2022.
It includes information such as teams, venues, toss winners, match winners,
and match results.
""")

st.write("Number of Rows:", df.shape[0])
st.write("Number of Columns:", df.shape[1])

st.subheader("Sample Data")
st.dataframe(df.head())


st.header("Data Cleaning")

st.subheader("Missing Values")
st.write(df.isnull().sum())

st.subheader("Duplicate Records")
st.write(df.duplicated().sum())


st.sidebar.header("Filters")

season = st.sidebar.selectbox(
    "Select Season",
    sorted(df["Season"].unique())
)

filtered_df = df[df["Season"] == season]


st.header("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Matches", len(filtered_df))
col2.metric("Total Teams", filtered_df["Team1"].nunique())
col3.metric("Venues", filtered_df["Venue"].nunique())


st.subheader("Team Wins")

wins = filtered_df["WinningTeam"].value_counts()

fig1 = px.bar(
    x=wins.index,
    y=wins.values,
    labels={"x": "Team", "y": "Wins"},
    title="Team Wins"
)

st.plotly_chart(fig1, use_container_width=True)


st.subheader("Toss Decision Analysis")

fig2 = px.pie(
    filtered_df,
    names="TossDecision",
    title="Toss Decision Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Top 10 Venues")

venue = filtered_df["Venue"].value_counts().head(10)

fig3 = px.bar(
    x=venue.index,
    y=venue.values,
    labels={"x": "Venue", "y": "Matches"},
    title="Top Venues"
)

st.plotly_chart(fig3, use_container_width=True)


st.subheader("Matches by Season")

season_count = df["Season"].value_counts().sort_index()

fig4 = px.line(
    x=season_count.index,
    y=season_count.values,
    labels={"x": "Season", "y": "Matches"},
    title="Season-wise Matches"
)

st.plotly_chart(fig4, use_container_width=True)


st.subheader("Margin Distribution")

fig5 = px.histogram(
    filtered_df,
    x="Margin",
    title="Match Winning Margin Distribution"
)

st.plotly_chart(fig5, use_container_width=True)
st.success("IPL AI Dashboard Completed Successfully ✅")