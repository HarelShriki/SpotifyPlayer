import pickle

secrets = {
    "CLIENT_ID": "f8ca2dc9fdda48fda7550a8d147668e9",
    "CLIENT_SECRET": "512fb012fd694628bc795f2d7803b975",
    "REDIRECT_URI": "http://127.0.0.1:5000/callback"
}

with open("AppKey.dat", "wb") as f:
    pickle.dump(secrets, f)

print("AppKey.dat update")