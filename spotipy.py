import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
import os

load_dotenv()

APP_CLIENT_ID = os.environ("SPOTIFY_CLIENT_ID")
APP_CLIENT_SECRET = os.environ("SPOTIFY_CLIENT_SECRET")
APP_REDIRECT_URL = os.environ("SPOTIFY_REDIRECT_URL")


sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id="APP_CLIENT_ID",
                                               client_secret="APP_CLIENT_SECRET",
                                               redirect_uri="APP_REDIRECT_URI",
                                               scope="user-library-read"))