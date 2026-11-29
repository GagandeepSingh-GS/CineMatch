CineMatch – Movie Recommendation System

Discover movies by title, genre, and franchise.

---

Project Overview

CineMatch is a movie recommendation system developed using Python and Streamlit. The main objective of this project is to help users discover movies based on their interests, preferred genres, and popular movie franchises.

The application provides an interactive platform where users can explore movies in different ways. Whether users are searching for a particular movie, exploring their favourite genres, or discovering films from popular franchises, CineMatch makes movie discovery simple and convenient.

The system uses content-based filtering techniques, including CountVectorizer and Cosine Similarity, to analyse movie genres and recommend movies with similar characteristics.

Key Features

1. Movie-Based Recommendations

Users can select a movie from the available list or enter a movie title manually. The system analyses the selected movie's genre information and recommends other movies with similar genre characteristics.

![Movie Recommendations preview](https://github.com/GagandeepSingh-GS/CineMatch/blob/main/Movie%20Recommendations%20image%2001.png)


2. Genre-Based Recommendations

Users can select one or multiple genres according to their interests. The application filters the movie dataset and displays movies that match the selected categories.

![Genre images preview](https://github.com/GagandeepSingh-GS/CineMatch/blob/main/Genre%20images%2002.png)


3. Franchise-Based Exploration

CineMatch allows users to explore movies from popular franchises such as Marvel, DC, Harry Potter, Mission Impossible, Star Wars, and Transformers.

![Franchises image preview](https://github.com/GagandeepSingh-GS/CineMatch/blob/main/Franchises%20image%2003.png)


This feature makes it easier for users to discover movies belonging to their favourite movie series and franchises.

4. Interactive User Interface

The application is developed using Streamlit, providing a simple and interactive web-based interface. Users can easily navigate between different recommendation options and explore movies without requiring technical knowledge.

Technologies and Libraries

Technology| Purpose
Python| Main programming language used to develop the application and recommendation logic.
Streamlit| Used to build the interactive web-based user interface.
Pandas| Used for loading, cleaning, and managing movie dataset information.
Scikit-learn| Provides machine learning tools for implementing the recommendation system.
CountVectorizer| Converts movie genre text into numerical vectors.
Cosine Similarity| Measures similarity between movies based on their genre vectors.

How It Works

CineMatch follows a content-based filtering approach to generate movie recommendations.

1. Dataset Loading

The application loads movie information from the "movies.csv" dataset using the Pandas library. The dataset contains movie titles and their corresponding genre information.

2. Data Preprocessing

The dataset is processed to handle missing genre values and clean the available genre information. This helps prepare the data for further analysis.

3. Text Vectorization

CountVectorizer converts movie genre information into numerical vectors. These vectors allow the system to analyse and compare movie characteristics.

4. Similarity Calculation

Cosine Similarity calculates the similarity between the selected movie and other movies in the dataset. Movies with similar genre information receive higher similarity scores.

5. Recommendation Generation

Based on the calculated similarity scores, the system identifies and displays the top five similar movie recommendations.

6. Genre and Franchise Filtering

Users can also explore movies by selecting their preferred genres or browsing available movie franchises.

Project Structure

The repository contains the following files:

CineMatch

├── movie.py

├── movies.csv

├── dc.jpg

├── default.jpg

├── fast.jpg

├── harry.jpg

├── marvel.jpg

├── mi.jpg

├── star.jpg

├── Transformers.jpg


└── README.md

File Descriptions

- movie.py: Main Python file containing the Streamlit application, recommendation functions, and user interface.
- movies.csv: Dataset containing movie titles and genre information.
- Image Files: Images used for displaying movie franchise-related visuals and the default application image.
- README.md: Documentation containing project information, features, technologies, and installation instructions.

Installation and Setup

Follow the steps below to download and run CineMatch on your local machine.

Step 1: Clone the Repository

Open your terminal or command prompt and execute:

git clone https://github.com/GagandeepSingh-GS/CineMatch.git

Step 2: Navigate to the Project Directory

cd CineMatch

Step 3: Install Required Libraries

Install the necessary Python libraries using:

pip install streamlit pandas scikit-learn

Step 4: Run the Application

Execute the following command:

streamlit run movie.py

After running the command, Streamlit will provide a local URL in the terminal. Open that URL in your web browser to access the CineMatch application.

Project Objectives

- Develop a movie recommendation system using Python and machine learning techniques.
- Understand and implement content-based filtering.
- Apply text vectorization and cosine similarity in a practical application.
- Work with real-world movie dataset information.
- Develop an interactive web application using Streamlit.
- Provide multiple ways for users to discover and explore movies.

Future Enhancements

Although CineMatch provides basic movie recommendation functionality, several improvements can be introduced in the future:

- Movie Poster Integration: Add movie posters and additional movie information to make recommendations more informative.
- Rating-Based Recommendations: Include movie ratings and popularity scores to improve recommendation quality.
- Improved Recommendation Accuracy: Use additional movie features to generate more relevant and diverse recommendations.
- Movie Database API Integration: Connect an external movie database API to retrieve updated movie information.
- User Accounts: Introduce user accounts and personalized recommendation history to provide a more customized experience.

Limitations

- Recommendations depend on the availability and quality of information in the movie dataset.
- Movie-based recommendations primarily use genre similarity rather than individual user preferences.
- Genre and franchise recommendations depend on the filtering logic implemented in the application.
- The variety and accuracy of recommendations are limited by the available dataset and its information.

Conclusion

CineMatch demonstrates the practical implementation of machine learning concepts in a real-world movie recommendation application.

By combining Python, Streamlit, Pandas, CountVectorizer, and Cosine Similarity, the project provides an interactive platform for discovering movies through title-based, genre-based, and franchise-based exploration.

This project also provides practical experience in Python programming, data preprocessing, machine learning techniques, content-based filtering, and web application development.

Author

Gagandeep Singh

B.Tech – Computer Science Engineering
Data Science and Machine Learning

Project Purpose: Developed for educational purposes as a practical implementation of Python programming, machine learning, and web application development.

