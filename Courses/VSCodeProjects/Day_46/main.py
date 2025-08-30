import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth

CLIENT_ID = 'f4db89ef13684b18a24d9de2a976f861'
CLIENT_SECRET = '83d45485de7b4ba789c47b35103092e5'
REDIRECT_URI = 'https://example.com/callback'

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope="playlist-modify-private",
        redirect_uri="https://example.com/callback",
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        show_dialog=True,
        cache_path="token.txt",
        username='31diasnxzha56jty4xdnlposjsdq', 
    )
)
user_id = sp.current_user()["id"]
date = input('What year would you like to travel? (YYYY-MM-DD): ')

header = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}

url = "https://www.billboard.com/charts/hot-100/" + date
response = requests.get(url=url, headers=header)

soup = BeautifulSoup(response.text, 'html.parser')
song_names_spans = soup.select('li ul li h3')
song_names = [song.getText().strip() for song in song_names_spans]

song_uris = []
year = date.split('-')[0]
for song in song_names:
    result = sp.search(q=f'track:{song} year:{year}', type='track')
    print(result)
    try:
        uri = result['tracks']['items'][0]['uri']
        song_uris.append(uri)
    except IndexError:
        print(f'{song} doesn`t exist in Spotify. Skipped.')

playlist = sp.user_playlist_create(user=user_id, name=f'{date} Billboard 100', public=False)
sp.playlist_add_items(playlist_id=playlist['id'], items=song_uris)