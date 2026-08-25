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
    # Paths
    current_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(current_dir, ".env")
    output_path = os.path.join(current_dir, "output.mp3")

    # Load credentials
    env = load_env(env_path)
    api_key = env.get("ELEVENLABS_API_KEY")
    voice_id = env.get("ELEVENLABS_VOICE_ID")

    if not api_key:
        print("Error: ELEVENLABS_API_KEY not found in .env")
        return
    if not voice_id:
        print("Error: ELEVENLABS_VOICE_ID not found in .env")
        return

    print(f"Loaded API Key: {api_key[:6]}...{api_key[-4:]}")
    print(f"Loaded Voice ID: {voice_id}")

    # Configure the API request
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    
    # We will test the voice with a clear, nice text
    text_to_say = "Hello shravan, this is a test of the Eleven Labs voice synthesis script. The audio was generated successfully using your custom voice."
    
    payload = {
        "text": text_to_say,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    }
    
    headers = {
        "Content-Type": "application/json",
        "xi-api-key": api_key,
        "accept": "audio/mpeg"
    }

    req_data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=req_data, headers=headers, method="POST")

    print("Sending request to ElevenLabs API...")
    try:
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                audio_data = response.read()
                with open(output_path, "wb") as audio_file:
                    audio_file.write(audio_data)
                print(f"Success! Audio saved to: {output_path}")
                print(f"File size: {len(audio_data) / 1024:.2f} KB")
            else:
                print(f"Failed with status code: {response.status}")
    except urllib.error.HTTPError as e:
        if e.code == 402:
            print("\n[Warning] HTTP Error 402: Payment Required.")
            print("Your ElevenLabs free tier account cannot use library voices via the API.")
            print("Retrying with the default premade voice 'Rachel' (21m00Tcm4TlvDq8ikWAM)...")
            
            # Use default voice ID
            fallback_voice_id = "21m00Tcm4TlvDq8ikWAM"
            fallback_url = f"https://api.elevenlabs.io/v1/text-to-speech/{fallback_voice_id}"
            
            fallback_req = urllib.request.Request(fallback_url, data=req_data, headers=headers, method="POST")
            try:
                with urllib.request.urlopen(fallback_req) as response:
                    if response.status == 200:
                        audio_data = response.read()
                        with open(output_path, "wb") as audio_file:
                            audio_file.write(audio_data)
                        print(f"Success with fallback! Audio saved to: {output_path}")
                        print(f"File size: {len(audio_data) / 1024:.2f} KB")
                    else:
                        print(f"Fallback failed with status code: {response.status}")
            except urllib.error.HTTPError as fe:
                print(f"Fallback failed: HTTP Error {fe.code} - {fe.reason}")
                try:
                    error_details = fe.read().decode("utf-8")
                    print(f"Details: {error_details}")
                except Exception:
                    pass
            except Exception as fe:
                print(f"Fallback failed: {fe}")
        else:
            print(f"HTTP Error: {e.code} - {e.reason}")
            try:
                error_details = e.read().decode("utf-8")
                print(f"Details: {error_details}")
            except Exception:
                pass
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
