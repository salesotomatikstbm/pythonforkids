favorite_movies = []

def display_movies():
    print("Your Favorite Movies:")
    for movie in favorite_movies:
        print(f"- {movie}")

while True:
    movie = input("Enter the name of your favorite movie (or 'done' to finish): ")
    if movie.lower() == 'done':
        break
    favorite_movies.append(movie)

display_movies()
