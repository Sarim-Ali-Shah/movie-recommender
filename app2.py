import streamlit as st
import pandas as pd
import requests 
import pickle

# Load the movies dictionary and similarity matrix
movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)

import gzip
with gzip.open("similarity.pkl.gz", "rb") as f:
    similarity = pickle.load(f)


# Custom CSS for black theme styling with wider text area
st.markdown("""
    <style>
    /* General page styling */
    body {
        background-color: #1a1a1a;
        font-family: 'Arial', sans-serif;
    }
    .stApp {
        background-color: #222222;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
        max-width: 1200px;
        margin: auto;
        color: #e0e0e0;
    }
    /* Title styling */
    h1 {
        color: #ffffff;
        text-align: center;
        font-size: 2.5em;
        margin-bottom: 20px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    /* Selectbox styling */
    .stSelectbox > div > div > div {
        background-color: #333333;
        border: 1px solid #555555;
        border-radius: 5px;
        padding: 10px;
        font-size: 1.1em;
        color: #e0e0e0;
    }
    /* Button styling */
    .stButton > button {
        background-color: #e50914;
        color: white;
        border: none;
        border-radius: 5px;
        padding: 10px 20px;
        font-size: 1.1em;
        transition: background-color 0.3s;
    }
    .stButton > button:hover {
        background-color: #b20710;
    }
    /* Movie title text */
    .stText {
        font-size: 1em;
        font-weight: bold;
        color: #ffffff;
        text-align: center;
        margin-bottom: 10px;
        width: 100%;
        max-width: 200px; /* Increased width for text */
        padding: 5px;
        overflow-wrap: break-word; /* Ensure text wraps */
        overflow: hidden;
        text-overflow: ellipsis;
        line-height: 1.2em; /* Adjust line height for better readability */
        min-height: 2.4em; /* Ensure enough height for two lines of text */
    }
    /* Movie poster images */
    .stImage > img {
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.5);
        transition: transform 0.3s;
        width: 100%;
        max-width: 200px; /* Match text width for consistency */
        height: auto;
    }
    .stImage > img:hover {
        transform: scale(1.05);
    }
    /* Columns layout */
    .stColumn {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 10px;
        width: 100%;
    }
    /* Recommendation header */
    .recommendation-header {
        font-size: 1.5em;
        color: #e0e0e0;
        text-align: center;
        margin: 20px 0;
        font-weight: bold;
    }
    /* Ensure placeholder text in selectbox is visible */
    .stSelectbox label {
        color: #e0e0e0;
    }
    </style>
""", unsafe_allow_html=True)

st.title("Movies Recommendation System")

selected_movie = st.selectbox("Enter your favourite Movie Name", movies['title'].values, index=None, placeholder="Select a movie")

def fetch_poster(movie_id):
    TMDB_API_KEY = st.secrets["TMDB_API_KEY"]
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?language=en-US&api_key={TMDB_API_KEY}"
    response = requests.get(url)
    data = response.json()
    return "http://image.tmdb.org/t/p/w500/" + data["poster_path"]

def recommend(movie_name):
    movie_index = movies[movies["title"] == movie_name].index[0]
    distances = similarity[movie_index]
    top_5 = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies = []
    recommended_posters = []
    for i in top_5:
        movie_id = movies.iloc[i[0]].id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_posters

if st.button("Show Recommendation"):
    st.markdown('<p class="recommendation-header">Top 5 similar movies you may also like:</p>', unsafe_allow_html=True)
    names, posters = recommend(selected_movie)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(posters[0])
    with col2:
        st.text(names[1])
        st.image(posters[1])
    with col3:
        st.text(names[2])
        st.image(posters[2])
    with col4:
        st.text(names[3])
        st.image(posters[3])
    with col5:
        st.text(names[4])
        st.image(posters[4])