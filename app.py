import base64
import hashlib
import asyncio
import json
import secrets
from pathlib import Path
from websockets.asyncio.server import serve

def load_env():
    values = {}
    env_file = Path(__file__).with_name(".env")
    for line in env_file.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values

env = load_env()
IP_ADDRESS = env["IP_ADDRESS"]
PASSWORD = env["PASSWORD"]

def make_hash(text):
    digest = hashlib.sha256(text.encode()).digest()
    return base64.b64encode(digest).decode()

async def handler(websocket):
    # challenge that Moblin mixes with the password to ensure connection
    challenge = secrets.token_hex(32)
    salt = secrets.token_hex(32)
    hello = {
        "hello": {
            "apiVersion": "0.1",
            "authentication": {"challenge": challenge, "salt": salt},
        }
    }
    await websocket.send(json.dumps(hello)) # dict -> text
    logged_in = False
    async for message in websocket:
        print(message)
        data = json.loads(message)
        if "ping" in data:
            await websocket.send(json.dumps({"pong": {}}))
        elif "identify" in data:
            first = make_hash(PASSWORD + salt)
            expected = make_hash(first + challenge)
            if data["identify"]["authentication"] != expected:
                await websocket.send(json.dumps({"identified": {"result": {"wrongPassword": {}}}}))
                print("Wrong password")
                return
            logged_in = True
            await websocket.send(json.dumps({"identified": {"result": {"ok": {}}}}))
            print("Moblin logged in!")
            start_stats = {"request": {"id": 1, "data": {"startStats": {}}}}
            await websocket.send(json.dumps(start_stats))
        elif "event" in data and logged_in:
            event = data["event"]["data"]
            if "stats" in event:
                stats = event["stats"]["data"]
                latitude = stats.get("latitude")
                longitude = stats.get("longitude")
                #print(latitude, longitude)

async def main():
    server = await serve(handler, IP_ADDRESS, 8765)
    await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())