import requests

url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

data = {
    "UCID": "ba38",
    "first_name": "Bryan",
    "last_name": "Araujo",
    "github_username": "bcas-code",
    "discord_username": "ba4622",
    "favorite_cartoon": "Courage the Cowardly Dog",
    "favorite_language": "Python",
    "movie_or_game_or_book": "Dark Souls",
    "section": "101"
}

try:
    response = requests.post(url, json=data)
    response.raise_for_status()
    print("Request successful!")
    print("Response:", response.json())
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
