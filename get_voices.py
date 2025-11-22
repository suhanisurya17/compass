"""
Quick script to list your ElevenLabs voices and their IDs
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("ELEVENLABS_API_KEY")

if not api_key:
    print("❌ No ELEVENLABS_API_KEY found in .env")
    exit(1)

url = "https://api.elevenlabs.io/v1/voices"
headers = {
    "Accept": "application/json",
    "xi-api-key": api_key
}

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()

    voices = response.json().get("voices", [])

    if not voices:
        print("❌ No voices found in your account!")
        print("\n📝 To fix this:")
        print("1. Go to https://elevenlabs.io/app/voice-library")
        print("2. Pick a voice and click 'Add to My Voices'")
        print("3. Run this script again")
    else:
        print(f"\n✅ Found {len(voices)} voice(s) in your account:\n")
        for i, voice in enumerate(voices, 1):
            print(f"{i}. {voice['name']}")
            print(f"   Voice ID: {voice['voice_id']}")
            print(f"   Category: {voice.get('category', 'N/A')}")
            print()

        print("\n📋 To use a voice, add this to your .env file:")
        print(f"ELEVENLABS_VOICE_ID={voices[0]['voice_id']}")

except requests.exceptions.RequestException as e:
    print(f"❌ Error: {e}")
    print("\n⚠️ Make sure your ELEVENLABS_API_KEY is correct")
