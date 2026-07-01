import os
from dotenv import load_dotenv
import requests


def get_games(api_key):
    url = 'https://api.rawg.io/api/games'
    params = {
        "key": api_key,
        "genres": "strategy",
        "page_size": 10,
        "metacritic": "10,100"
        "tags:" "multiplayer"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    games = response.json()["results"]
    return games


def get_screen(game_pk, api_key):
    url = f"https://api.rawg.io/api/games/{game_pk}/screenshots"
    params = {
        "key": api_key,
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    screens = response.json()["results"]
    return screens


def get_shop(game_pk, api_key):
    url = f"https://api.rawg.io/api/games/{game_pk}/stores"
    params = {
        "key": api_key,
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    shops = response.json()["results"]
    return shops


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    games = get_games(api_key)
    for game in games:
        game_name = game["name"]
        game_released = game["released"]
        game_slug = game["slug"]
        game_url = f"https://rawg.io/games/{game_slug}"
        print(f'''
    Название игры: {game_name}
    Дата выхода игры: {game_released}
    Ссылка на игру: {game_url}
        ''')
        screens = get_screen(game_slug, api_key)
        print("Скриншоты из игр: ")
        for screen in screens:
            print(screen["image"])
        shops = get_shop(game_slug, api_key)
        print("Где купить: ")
        for shop in shops:
            print(shop["url"])


if __name__ == '__main__':
    main()