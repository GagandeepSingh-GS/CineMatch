import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("movies.csv")
df['genres'] = df['genres'].fillna('')
df['genres_cleaned'] = df['genres'].str.replace('|', ' ', regex=False)
vectorizer = CountVectorizer()
genre_matrix = vectorizer.fit_transform(df['genres_cleaned'])
title_to_index = pd.Series(df.index, index=df['title'])
def show_franchise_image(franchise):
    image_map = {
        "Marvel": "marvel.jpg",
        "DC": "dc.jpg",
        "Harry Potter": "harry.jpg",
        "Fast & Furious": "fast.jpg",
        "Mission Impossible": "mi.jpg",
        "Transformers": "transformers.jpg",
        "Star Wars": "star.jpg",
    }

    image_file = image_map.get(franchise, "default.jpg")

    try:
        st.image(image_file, use_container_width=True)
    except:
        st.warning(f"Image '{image_file}' not found.")
def recommend_movies(title, top_n=5):
    if title not in title_to_index:
        return None
    idx = title_to_index[title]
    sim_scores = cosine_similarity(genre_matrix[idx], genre_matrix).flatten()
    similar_indices = sim_scores.argsort()[::-1][1:top_n+1]
    return df[['title', 'genres']].iloc[similar_indices]
def recommend_by_genre(genres_selected, top_n=5):
    if not genres_selected:
        return pd.DataFrame()
    genre_filter = '|'.join(genres_selected)
    return df[df['genres'].str.contains(genre_filter)][['title', 'genres']].head(top_n)
def get_universe_movies(universe):
    keywords = {
        "Marvel": ["Iron Man", "Avengers", "Thor", "Captain America", "Black Panther", "Guardians"],
        "DC": ["Batman", "Superman", "Wonder Woman", "Aquaman", "Justice League", "Shazam"],
        "Harry Potter": ["Harry Potter"],
        "Fast & Furious": ["Fast", "Furious"],
        "Mission Impossible": ["Mission: Impossible"],
        "Star Wars": ["Star Wars"],
        "Transformers": ["Transformers"]
    }
    if universe in keywords:
        pattern = '|'.join(keywords[universe])
        return df[df['title'].str.contains(pattern, case=False, na=False)][['title', 'genres']]
    return pd.DataFrame()
def display_recommendations(dataframe):
    for _, row in dataframe.iterrows():
        st.markdown(f"""
            <div style="background-color:#8B0000;padding:16px 20px;border-radius:12px;margin:10px 0;
                        box-shadow: 0 2px 6px rgba(0,0,0,0.3); color: #fff;">
                <h4 style="color:#fff;margin-bottom:6px;">🎬 {row['title']}</h4>
                <p style="margin:4px 0;"><strong>Genres:</strong> {row['genres']}</p>
            </div>
        """, unsafe_allow_html=True)
st.set_page_config(page_title="🎬 Movie Recommender", layout="centered")
st.sidebar.title("🎞 Explore Franchises")
franchise = st.sidebar.selectbox("Choose a Franchise", [
    "None", "Marvel", "DC", "Harry Potter", "Fast & Furious","Transformers", 
    "Mission Impossible", "Star Wars", ])
st.title("🎥 Welcome to CineMatch")
if franchise != "None":
    show_franchise_image(franchise)
    st.markdown(f"### 🎬 Showing Movies from *{franchise}* Universe")
    universe_movies = get_universe_movies(franchise)
    if not universe_movies.empty:
        display_recommendations(universe_movies.head(10))
    else:
        st.info("No matching movies found in the dataset.")
else:
    show_franchise_image("default")
    st.markdown("##### Find your next favorite movie — based on what you love!")
    st.markdown("> “Cinema is a matter of what’s in the frame and what’s out.” – Martin Scorsese")
    st.markdown("---")
    st.write("### 👉 How would you like to get recommendations?")
    choice = st.radio("Choose one:", ["By Movie Title", "By Genre"])

    # -- Recommend by Movie Title --
    if choice == "By Movie Title":
        movie_list = ['-- Select a movie --'] + sorted(df['title'].unique())
        selected_movie = st.selectbox("Pick a movie:", movie_list, index=0)

        st.markdown("Or type a movie name:")
        typed_movie = st.text_input("Search for a movie", placeholder="Start typing...")

        search_title = typed_movie.strip() if typed_movie else (selected_movie if selected_movie != '-- Select a movie --' else '')

        if st.button("🎯 Recommend Similar Movies"):
            if search_title:
                results = recommend_movies(search_title)
                if results is not None:
                    st.success(f"Showing recommendations for: *{search_title}*")
                    display_recommendations(results)
                else:
                    st.error("❌ Movie not found. Try typing or using the dropdown.")
            else:
                st.warning("Please select or type a movie title first.")

    # -- Recommend by Genre --
    elif choice == "By Genre":
        st.markdown("🎭 Choose one or more genres:")
        all_genres = sorted(set(g for sub in df['genres'].str.split('|') for g in sub if g))
        selected_genres = st.multiselect("Genres:", all_genres)

        if st.button("🎬 Recommend by Genre"):
            genre_results = recommend_by_genre(selected_genres)
            if not genre_results.empty:
                st.success(f"Top movies in genres: {', '.join(selected_genres)}")
                display_recommendations(genre_results)
            else:
                st.warning("No results for selected genres. Try a different combination.")
st.markdown("---")
st.caption("Made with ❤ by CineMatch · Powered by Streamlit")