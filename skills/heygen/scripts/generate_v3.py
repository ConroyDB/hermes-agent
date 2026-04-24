#!/usr/bin/env python3
import json
import argparse
import urllib.request
import urllib.error
import sys

API_KEY = "sk_V2_hgu_khKxix6GWp0_2e3p8zrCnsBic7RdyeqAbC4gBnX6l7Yy"

def generate_video(prompt, avatar_id, voice_id):
    url = "https://api.heygen.com/v3/video-agents"
    
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }
    
    payload = {
        "prompt": prompt,
        "avatar_id": avatar_id,
        "voice_id": voice_id
    }
    
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers=headers, method='POST')
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            print(json.dumps(result, indent=2))
            return True
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code}: {e.read().decode('utf-8')}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate HeyGen v3 Video")
    parser.add_argument("--prompt", required=True, help="The script text for the avatar")
    parser.add_argument("--avatar_id", required=True, help="HeyGen Avatar ID")
    parser.add_argument("--voice_id", required=True, help="HeyGen Voice ID")
    
    args = parser.parse_args()
    success = generate_video(args.prompt, args.avatar_id, args.voice_id)
    if not success:
        sys.exit(1)
