import requests

API_KEY = "7ef2277e"

def search_movie(title):
    url = "https://www.omdbapi.com/"
    params = {
        "t": title,
        "apikey": API_KEY,
        "plot": "short"
    }
    
    r = requests.get(url, params=params, timeout=10)
    data = r.json()

    if data.get("Response") == "False":
        return None

    return {
        "title": data["Title"],
        "year": data["Year"],
        "rating": data["imdbRating"],
        "genres": data["Genre"],
        "plot": data["Plot"],
        "poster": data["Poster"]
    }

def get_yes_no(prompt="Enter Y or N to keep searching: "):
    """
    Continuously prompts the user until they enter 'Y' or 'N'.
    Returns True for 'Y', False for 'N'.
    """
    while True:
        try:
            choice = input(prompt).strip().upper()  # Remove spaces, make uppercase
            if choice in ("Y", "N"):
                if choice == "Y":
                    return True
                if choice == "N":
                    return False  # True if Y, False if N
            else:
                print("Invalid input. Please enter only 'Y' or 'N'.")
        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted. Defaulting to 'N'.")
            return  

    
if __name__ == "__main__":
    
    keep_searching = True

    while keep_searching:
        movie = search_movie(input("Enter title of movie or TV show: "))
        
        try:
            for key, value in movie.items():
                print(f"{key}: {value}")
        except AttributeError:
            print(f"No movie was found with that title.")
        
        keep_searching = get_yes_no()
        
        
