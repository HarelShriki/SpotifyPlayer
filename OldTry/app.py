from flask import Flask, request, redirect, session, render_template, jsonify
from config import SESSION_SECRET, UPDATE_INTERVAL
from spotify_service import get_spotify_oauth, SpotifyClient
import time

app = Flask(__name__)
app.secret_key = SESSION_SECRET

# --- Auth Routes ---

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/authorize')
def authorize():
    sp_oauth = get_spotify_oauth()
    auth_url = sp_oauth.get_authorize_url()
    return redirect(auth_url)

@app.route('/callback')
def callback():
    sp_oauth = get_spotify_oauth()
    session.clear()
    code = request.args.get('code')
    token_info = sp_oauth.get_access_token(code)
    session["token_info"] = token_info
    return redirect('/status')

# --- UI Route ---

@app.route('/status')
def status():
    token_info = session.get("token_info")
    if not token_info: 
        return redirect('/')
    
    client = SpotifyClient(token_info)
    track_data = client.get_current_track_dict()
    
    # Passing the update interval from config.py to the HTML
    return render_template('status.html', 
                           track_info=track_data, 
                           update_interval=UPDATE_INTERVAL)

# --- API Routes (For JavaScript Polling) ---

@app.route('/api/current-track')
def get_current_track_api():
    token_info = session.get("token_info")
    if not token_info:
        return jsonify({"error": "Unauthorized"}), 401
    
    try:
        client = SpotifyClient(token_info)
        track_data = client.get_current_track_dict()
        
        if not track_data:
            return jsonify({"is_playing": False})
            
        return jsonify(track_data)
    except Exception as e:
        print(f"API Route Error: {e}")
        return jsonify({"error": "Internal Server Error"}), 500

@app.route('/control/<action>')
def control(action):
    token_info = session.get("token_info")
    if not token_info:
        return jsonify({"status": "error", "message": "No token"}), 401
    
    client = SpotifyClient(token_info)
    
    if action == "play": client.play_track()
    elif action == "pause": client.pause_track()
    elif action == "next": client.next_track()
    elif action == "prev": client.previous_track()
    
    return jsonify({"status": "success", "action": action})

if __name__ == '__main__':
    app.run(port=5000, debug=True)