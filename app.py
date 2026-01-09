import warnings
warnings.filterwarnings("ignore")

import pickle
import streamlit as st
import requests


TMDB_API_KEY = st.secrets["TMDB_API_KEY"]

def fetch_poster(movie_title):
    url = "https://api.themoviedb.org/3/search/movie"

    params = {
        "api_key": TMDB_API_KEY,
        "query": movie_title
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data["results"]:
        poster_path = data["results"][0]["poster_path"]
        return "https://image.tmdb.org/t/p/w500" + poster_path

    return None


def recommend(movie):
    if movie not in movies['title'].values:
        st.error("❌ Movie not found in database")
        return [],[]

    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movie_indices = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movie_indices:
        title = movies.iloc[i[0]].title
        recommended_movies.append(title)

        poster = fetch_poster(title)
        recommended_posters.append(poster)

    return recommended_movies, recommended_posters

similarity = pickle.load(open('similarity.pkl','rb'))

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700&family=Poppins:wght@300;400;500&display=swap');

    /* 1. Page Background */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        background-attachment: fixed;
    }

    /* 2. Title Styling */
    h1 {
        font-family: 'Montserrat', sans-serif;
        color: #ffffff !important;
        text-align: center;
    }

    p, label {
        font-family: 'Poppins', sans-serif;
        color: #e0e0e0;
    }

    /* 3. Selectbox Main Container (Light Grey) */
    div[data-baseweb="select"] > div {
        background-color: #333333 !important;
        border-radius: 8px;
        border: 1px solid #555555 !important;
    }

    /* 4. THE FIX: Targeting the specific 'Selected Value' text containers */
    /* This targets the input, the placeholder, and the final selected text label */
    div[data-baseweb="select"] * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }

    /* Specific fix for the 'pill' or text block that appears after selection */
    div[data-testid="stSelectbox"] div[data-baseweb="select"] div {
        color: #ffffff !important;
    }

    /* 5. Dropdown Menu (White Background) */
    div[role="listbox"] {
        background-color: #ffffff !important;
        border-radius: 8px !important;
    }

    /* 6. Individual item text (Black for visibility on white) */
    div[role="option"] p {
        color: #000000 !important;
        font-weight: 500;
    }

    /* 7. Hover effect */
    div[role="option"]:hover {
        background-color: #ff4b4b !important;
    }

    div[role="option"]:hover p {
        color: #ffffff !important;
    }

    /* Button */
    .stButton>button {
        font-family: 'Montserrat', sans-serif;
        background-color: #ff4b4b;
        color: white;
        border-radius: 8px;
        width: 100%;
    }
    
    div[data-testid="stCaption"] {
        color: #ffffff !important;
        font-size: 10px;
        font-weight: 600;
    }

    </style>
    """,
    unsafe_allow_html=True
)

st.title("🎥 Movie Recommender System")
st.write("Discover movies tailored to your taste")

movies = pickle.load(open('movie.pkl', 'rb'))
movie_titles = movies['title'].values

selected_movie = st.selectbox(
    "🎬 Select a movie",
    movie_titles
)

st.write("You selected:", selected_movie)

if st.button('Recommend'):
    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for col, name, poster in zip(cols, names, posters):
        with col:
            if poster:
                st.image(poster, use_container_width=True)
            st.markdown(
                f"<p style='color:white; font-weight:600; text-align:center;'>🍿{name}</p>",
                unsafe_allow_html=True
            )





