import pickle
import os

# Load secrets from binary file
def load_secrets():
    file_path = "AppKey.dat"
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Error: {file_path} not found.")
    
    with open(file_path, "rb") as f:
        return pickle.load(f)

# Global configuration variables
secrets = load_secrets()
CLIENT_ID = secrets["CLIENT_ID"]
CLIENT_SECRET = secrets["CLIENT_SECRET"]
REDIRECT_URI = secrets["REDIRECT_URI"]
#SCOPE = "user-read-currently-playing"
SCOPE = "user-read-currently-playing user-modify-playback-state user-read-playback-state"

#SCOPE = "user-read-currently-playing user-modify-playback-state user-read-playback-state streaming user-read-email user-private"
#SCOPE = "streaming user-read-email user-private user-read-playback-state user-modify-playback-state user-read-currently-playing"
SESSION_SECRET = "any_random_string_for_session"
# Add this to your config.py
UPDATE_INTERVAL = 10*1000  # 1000ms = 1 second