# Heads-Up Display for Livestreams

Setup the environment (PowerShell)
```
python -m venv .venv
.\.venv\Activate\Scripts.ps1
pip install -r requirements.txt
```

Obtain the env file:
```copy .env.example .env```

Make sure the password is the same as the one set in Moblin. IP is fine as-is.

Start the Websocket:
```py app.py```

# Moblin websocket client setup (on iPhone)

Ensure location services are turned on for Moblin if you want longitude, latitude and other location-based data such as weather, speed, gust and altitude.

Password Setup:

```Settings > Remote Control > Password > (enter your password here)```

Websocket Setup (where IPv4 is your IPv4 address):

```Settings > Remote Control > Streamer > Assistant > URL > ws://IPv4:8765```

Make sure both your iPhone and the computer running stream-hud are on the same network

# Currently planned components:
+ minimap (GTA-style)
+ statistics (time, weather, speed)
+ .. more to come