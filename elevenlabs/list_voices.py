import os
import json
import urllib.request
import urllib.error

def load_env(env_path):
    env_vars = {}
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    if "=" in line:
                        key, val = line.split("=", 1)
                        env_vars[key.strip()] = val.strip()
    return env_vars

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(current_dir, ".env")
    env = load_env(env_path)
    api_key = env.get("ELEVENLABS_API_KEY")

    if not api_key:
        print("Error: ELEVENLABS_API_KEY not found in .env")
        return

    url = "https://api.elevenlabs.io/v1/voices"
    headers = {
        "xi-api-key": api_key
    }

    req = urllib.request.Request(url, headers=headers, method="GET")

    print("Fetching available voices from ElevenLabs...")
    try:
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                data = json.loads(response.read().decode("utf-8"))
                voices = data.get("voices", [])
                print(f"\nFound {len(voices)} voices:")
                for voice in voices:
                    name = voice.get("name")
                    voice_id = voice.get("voice_id")
                    category = voice.get("category")
                    print(f"- {name} (ID: {voice_id}) [Category: {category}]")
            else:
                print(f"Failed with status code: {response.status}")
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}")
        try:
            print(f"Details: {e.read().decode('utf-8')}")
        except Exception:
            pass
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
