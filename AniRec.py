import requests
import json

base_url = "https://kitsu.io/api/edge/anime"

def jprint(object): #This function presents JSON data in a readable format.
    text = json.dumps(object, sort_keys=True, indent=4)
    print(text)



def introduction(): #This function introduces the program to user.
    name = input("Enter your name: ")
    print("   AniRec")
    print(f"Hello {name}! Welcome to Anime Recommendations!\n"
        f"Please tell me what you would prefer and I shall give you an anime.")
    return name

def get_genre(): #This function displays a genre menu and returns the matching genre from a dictionary.
    print("""Please choose your genre:
    1. Action
    2. Adventure
    3. Comedy
    4. Drama
    5. Fantasy
    6. Horror
    7. Romance
          """)
    user_input = input("Enter your choice: ")
    genre_map = {
        "1": "action",
        "2": "adventure",
        "3": "comedy",
        "4": "drama",
        "5": "fantasy",
        "6": "horror",
        "7": "romance"
    }

    return genre_map.get(user_input)

def search_anime(genre_id): #This function searches for an anime using get, and limits the anime count to 20.
    params = {
        "filter[categories]": genre_id,
        "page[limit]": 20,
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
    except requests.exceptions.RequestException:
        print("Something went wrong connecting to the anime database. Please try again.")
        return []

    data = response.json()

    if len(data.get("data", [])) == 0:
        print("No anime found for this genre.")
        return []

    return data.get("data", [])

def show_results(anime_list, start, count = 5): #This function shows the results in an organized way.
    listt = anime_list[start:start + count]
    if len(listt) == 0:
        print("No more anime found in this genre.")
        return False
    for anime in listt:
        title = anime["attributes"]["canonicalTitle"]
        rating = anime["attributes"]["averageRating"]
        print(f"{title} - {rating}")
    return True


if __name__ == "__main__":
    introduction()
    done = False
    while done == False: #Keeps running until the user finds an anime to watch.
        genre = get_genre()
        if genre is None:
            print("Invalid Genre")
            continue
        anime_list = search_anime(genre)
        index = 0
        while True:
            found_any = show_results(anime_list, index)
            if not found_any:
                print("No anime found in this genre.")
                break

            liked = input("Did you find something you like? (yes/no): ").lower()

            if liked == "yes":
                print("Great! Enjoy your anime! See you again when you finish your anime.")
                done = True
                break
            elif liked == "no":
                while True:
                    choice = input(
                        "Type 'more' for more anime in this genre, or 'change' to pick a different genre: ").lower()
                    if choice == "more":
                        index += 5
                        break
                    elif choice == "change":
                        break
                    else:
                        print("Please type 'more' or 'change'.")
                if choice == "change":
                    break
            else:
                print("Please type 'yes' or 'no'.")