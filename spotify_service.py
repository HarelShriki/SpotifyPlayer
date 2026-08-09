import spotipy
from spotipy.oauth2 import SpotifyOAuth
from config import CLIENT_ID, CLIENT_SECRET, REDIRECT_URI, SCOPE
from typing import Dict, Any, Optional

# Initialize Spotify OAuth helper
def get_spotify_oauth():
    return SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=SCOPE,
        show_dialog=True
    )

# Spotify Client logic class
class SpotifyClient:
    def __init__(self, token_info):
        # Authenticate with the provided access token
        self.sp = spotipy.Spotify(auth=token_info['access_token'])

    # Fetch track data for the frontend
    def get_current_track_dict(self):
        try:
            track = self.sp.current_user_playing_track()
            if track and track['item']:
                item = track['item']
                return {
                    "name": item['name'],
                    "artist": item['artists'][0]['name'],
                    "album_img": item['album']['images'][0]['url'],
                    "is_playing": track['is_playing']
                }
            return None
        except Exception as e:
            print(f"Fetch Error: {e}")
            return None
    
    # Play or resume playback
    def play_track(self):
        try:
            self.sp.start_playback()
        except Exception as e:
            print(f"Play Error: {e}")

    # Pause current playback
    def pause_track(self):
        try:
            self.sp.pause_playback()
        except Exception as e:
            print(f"Pause Error: {e}")

    # Skip to the next track
    def next_track(self):
        try:
            self.sp.next_track()
        except Exception as e:
            print(f"Next Error: {e}")

    # Skip to the previous track
    def previous_track(self):
        try:
            self.sp.previous_track()
        except Exception as e:
            print(f"Previous Error: {e}")