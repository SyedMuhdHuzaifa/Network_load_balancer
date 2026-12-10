import time
import requests
import json
from pathlib import Path

CHECK_INTERVAL = 5
SERVERS_FILE = Path(__file__).resolve().parents[1] / 'load_balancer_ui' / 'servers.json'

def load_servers():
    if SERVERS_FILE.exists():
        try:
            with open(SERVERS_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("❗ Error reading servers.json - invalid JSON format.")
    else:
        print(f"⚠️ {SERVERS_FILE} not found.")
    return {}

def check_server_health():
    print("🔍 Starting dynamic health checks using servers.json...")
    while True:
        servers = load_servers()
        if not servers:
            print("⚠️ No servers found to check.")
        for name, url in servers.items():
            try:
                r = requests.get(url.rstrip('/') + '/health', timeout=1)
                if r.status_code == 200:
                    print(f"✅ {name} is ONLINE")
                else:
                    print(f"⚠️ {name} is UNREACHABLE (Status: {r.status_code})")
            except requests.exceptions.RequestException:
                print(f"❌ {name} is OFFLINE")
        print("⏱️ Waiting for next check...\n")
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    check_server_health()
