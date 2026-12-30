# Heads-Up Display for Livestreams

Setup the environment
```
python -m venv .venv
pip install -r requirements.txt
```

Obtain the env file:
```copy .env.example .env```

Make sure the password is the same as the one set in Moblin. IP is fine as-is.


# Moblin websocket client setup
Password Setup:
```Settings > Remote Control > Password > (enter your password here)```

Websocket Setup (where IPv4 is your IPv4 address):
```Settings > Remote Control > Streamer > Assistant > URL > ws://IPv4:8765```

Make sure both your iPhone and the computer running stream-hud are on the same network

# Currently planned components:
+ minimap (GTA-style)
+ statistics (time, weather, speed)
+ .. more to come