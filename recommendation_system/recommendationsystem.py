import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = {
    "title": [ 
        "Interstellar",
        "Inception",
        "The Matrix",
        "Titanic",
        "Avengers",
        "Iron Man",
        "The Notebook",
        "Gravity",
        "The Martian",
        "Spider Man"
    ],


    "description": [

        "space science fiction astronaut future galaxy",

        "dream science fiction action thriller mind",

        "virtual reality science fiction technology action",

        "love romance drama ship ocean",

        "superhero action marvel fight team",

        "superhero technology robot action",

        "love romance emotional relationship",

        "space astronaut science fiction survival",

        "space astronaut mars survival science",

        "superhero action spider marvel"

    ]
}


df = pd.DataFrame(movies)




vectorizer = TfidfVectorizer()


movie_vectors = vectorizer.fit_transform(
    df["description"]
)




similarity = cosine_similarity(
    movie_vectors
)





def recommend(movie_name):


    if movie_name not in df["title"].values:

        print("Movie not found")
        return



  

    movie_index = df[
        df["title"] == movie_name
    ].index[0]



    

    scores = list(
        enumerate(similarity[movie_index])
    )



   

    scores = sorted(
        scores,
        key=lambda x:x[1],
        reverse=True
    )



    print("\nRecommended Movies for:", movie_name)

    print("--------------------------------")



    

    for i,score in scores[1:6]:


        print(
            df.iloc[i]["title"],
            " --> similarity:",
            round(score,2)
        )







print("MOVIE RECOMMENDATION SYSTEM")

print("---------------------------")


while True:


    movie = input(
        "\nEnter movie name (or exit): "
    ).title().strip()


    if movie.lower()=="exit":
        break


    recommend(movie)