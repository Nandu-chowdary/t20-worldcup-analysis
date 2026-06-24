import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="T20 World Cup Analysis", layout="wide")

# Load Data
matches = pd.read_csv("all_t20_world_cup_matches_results.csv")
players = pd.read_csv("all_t20_world_cup_players_list.csv")
final = pd.read_csv("wc_final_dataset.csv")

# Sidebar
menu = st.sidebar.selectbox(
    "Select Section",
    [
        "Home",
        "Dataset Overview",
        "Dataset Shapes",
        "Most Successful Teams",
        "Top Grounds",
        "Matches by Year",
        "Top Player Countries",
        "Correlation Heatmap",
        "Batting Ranking Comparison",
        "Bowling Ranking Comparison",
        "Conclusion"
    ]
)
col1, col2, col3 = st.columns(3)

col1.metric("Total Matches", len(matches))
col2.metric("Total Players", len(players))
col3.metric("Final Dataset Rows", len(final))

# Home
if menu == "Home":

    st.title("🏏 T20 World Cup Analysis Dashboard")

    st.markdown("""
### Project Objective

This project analyzes historical T20 World Cup data to understand:

- Team Performance
- Match Winning Trends
- Player Participation
- Ground Statistics
- Batting & Bowling Rankings

### Tools Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Streamlit

### Dataset Source

Kaggle T20 World Cup Dataset
""")

# Dataset Overview
elif menu == "Dataset Overview":

    st.header("📊 Matches Dataset")
    st.dataframe(matches.head())

    st.header("📊 Players Dataset")
    st.dataframe(players.head())

    st.header("📊 Final Dataset")
    st.dataframe(final.head())

# Dataset Shapes
elif menu == "Dataset Shapes":

    st.header("📈 Dataset Shapes")

    st.write("Matches Dataset:", matches.shape)
    st.write("Players Dataset:", players.shape)
    st.write("Final Dataset:", final.shape)
elif menu == "Most Successful Teams":

    st.header("🏆 Most Successful Teams")

    team_wins = matches['Winner'].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(10,5))

    team_wins.plot(
        kind='bar',
        ax=ax
    )

    plt.title("Most Successful Teams")
    plt.xlabel("Teams")
    plt.ylabel("Wins")

    st.pyplot(fig)
elif menu == "Top Grounds":

    st.header("🏟️ Top Grounds Hosting Matches")

    grounds = matches['Ground'].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(10,5))

    grounds.plot(
        kind='barh',
        ax=ax
    )

    plt.title("Top Grounds Hosting Matches")

    st.pyplot(fig)
elif menu == "Matches by Year":

    st.header("📅 Matches Played by Year")

    matches['Year'] = pd.to_datetime(
        matches['Match Date']
    ).dt.year

    year_matches = matches['Year'].value_counts().sort_index()

    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(
        year_matches.index,
        year_matches.values,
        marker='o'
    )

    plt.title("Matches Played by Year")

    st.pyplot(fig)
elif menu == "Top Player Countries":

    st.header("👥 Top Countries by Number of Players")

    fig, ax = plt.subplots(figsize=(10,5))

    players['Team'].value_counts().head(10).plot(
        kind='barh',
        ax=ax
    )

    plt.title("Top Countries by Number of Players")

    st.pyplot(fig)
elif menu == "Correlation Heatmap":

    st.header("🔥 Correlation Heatmap")

    numeric_cols = final.select_dtypes(include=['int64','float64'])

    fig, ax = plt.subplots(figsize=(10,6))

    sns.heatmap(
        numeric_cols.corr(),
        annot=True,
        cmap='coolwarm',
        ax=ax
    )

    st.pyplot(fig)
elif menu == "Batting Ranking Comparison":

    st.header("🏏 Team Batting Rankings")

    fig, ax = plt.subplots(figsize=(10,6))

    ax.scatter(
        final['Team1 Avg Batting Ranking'],
        final['Team2 Avg Batting Ranking']
    )

    plt.xlabel("Team1 Batting Ranking")
    plt.ylabel("Team2 Batting Ranking")
    plt.title("Batting Ranking Comparison")

    st.pyplot(fig)
elif menu == "Bowling Ranking Comparison":

    st.header("🎯 Team Bowling Rankings")

    fig, ax = plt.subplots(figsize=(10,6))

    ax.scatter(
        final['Team1 Avg Bowling Ranking'],
        final['Team2 Avg Bowling Ranking']
    )

    plt.xlabel("Team1 Bowling Ranking")
    plt.ylabel("Team2 Bowling Ranking")
    plt.title("Bowling Ranking Comparison")

    st.pyplot(fig)

# Conclusion
elif menu == "Conclusion":

    st.header("📝 Conclusion")

    st.write("""
    The T20 World Cup Analysis project provides insights into
    team performance, player participation, venue usage and
    ranking comparisons across different T20 World Cups.
    """)