import streamlit as st
import pandas as pd
import os
import sys

# Add the project root to sys.path to import from src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.analysis import (
    content_growth, content_type_distribution, top_countries, 
    genre_distribution, duration_analysis, rating_distribution
)
from src.visualization import (
    plot_content_type, plot_growth, plot_top_countries, 
    plot_genres, plot_duration_dist, plot_ratings
)

def main():
    st.set_page_config(page_title="Netflix Intelligence Dashboard", layout="wide", page_icon="🎬")
    
    # Custom CSS for Netflix theme
    st.markdown("""
        <style>
        .main {
            background-color: #141414;
            color: white;
        }
        .stMetric {
            background-color: #221F1F;
            padding: 15px;
            border-radius: 10px;
            border-left: 5px solid #E50914;
        }
        h1, h2, h3 {
            color: #E50914 !important;
        }
        </style>
    """, unsafe_allow_html=True)

    st.title("🎬 Netflix Intelligence Dashboard")
    st.markdown("---")

    # Load data
    data_path = 'data/processed/netflix_cleaned.csv'
    if not os.path.exists(data_path):
        st.error(f"Cleaned data not found at {data_path}. Please run the data cleaning pipeline first.")
        return

    df = pd.read_csv(data_path)

    # Sidebar: Advanced Filters
    st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/0/08/Netflix_2015_logo.svg", width=200)
    st.sidebar.title("Search & Filter")
    
    search_query = st.sidebar.text_input("Search Title/Director", "")
    
    selected_type = st.sidebar.multiselect(
        "Content Type", 
        df['type'].unique(), 
        default=df['type'].unique()
    )
    
    years = sorted(df['release_year'].unique().tolist(), reverse=True)
    selected_years = st.sidebar.slider("Release Year Range", min(years), max(years), (2000, 2021))
    
    ratings = df['rating'].dropna().unique().tolist()
    selected_ratings = st.sidebar.multiselect("Content Rating", ratings, default=ratings)

    # Filtering Logic
    mask = (
        df['type'].isin(selected_type) & 
        (df['release_year'] >= selected_years[0]) & 
        (df['release_year'] <= selected_years[1]) &
        (df['rating'].fillna('Unknown').isin(selected_ratings))
    )
    
    if search_query:
        mask = mask & (df['title'].str.contains(search_query, case=False) | df['director'].str.contains(search_query, case=False))
        
    filtered_df = df[mask]

    # Metrics
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Titles", len(filtered_df))
    m2.metric("Movies", len(filtered_df[filtered_df['type'] == 'Movie']))
    m3.metric("TV Shows", len(filtered_df[filtered_df['type'] == 'TV Show']))
    m4.metric("Avg Release Year", int(filtered_df['release_year'].mean()) if not filtered_df.empty else 0)

    st.markdown("---")

    # Layout: Dashboard Sections
    tab1, tab2, tab3 = st.tabs(["📊 Trends & Growth", "🌍 Geography & Genres", "⏱️ Duration & Ratings"])

    with tab1:
        st.subheader("Growth Trends")
        growth = content_growth(filtered_df)
        st.plotly_chart(plot_growth(growth), width='stretch')
        
        st.subheader("Content Mix")
        dist = content_type_distribution(filtered_df)
        st.plotly_chart(plot_content_type(dist), width='stretch')

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Global Contribution")
            countries = top_countries(filtered_df)
            st.plotly_chart(plot_top_countries(countries), width='stretch')
        
        with col2:
            st.subheader("Genre Popularity")
            genres = genre_distribution(filtered_df)
            st.plotly_chart(plot_genres(genres), width='stretch')

    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Movie Length Distribution")
            movie_dur, _ = duration_analysis(filtered_df)
            if not movie_dur.empty:
                st.plotly_chart(plot_duration_dist(movie_dur), width='stretch')
            else:
                st.info("No movies found in current selection.")
        
        with col2:
            st.subheader("Rating Distribution")
            ratings_dist = rating_distribution(filtered_df)
            st.plotly_chart(plot_ratings(ratings_dist), width='stretch')

    # Data Explorer
    with st.expander("🔍 Explore Raw Data"):
        st.write(f"Showing {len(filtered_df)} records")
        st.dataframe(filtered_df, width='stretch')

if __name__ == "__main__":
    main()
