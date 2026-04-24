#!/usr/bin/env python3
import json
import argparse
import urllib.request
import urllib.error
import sys

def trigger_render(script_text, duration_frames, composition_name):
    url = "https://sabrina-remotion-engine-794842605643.us-central1.run.app/render"
    
    headers = {
        "Content-Type": "application/json"
    }
    
    payload = {
        "script_text": script_text,
        "durationInFrames": int(duration_frames),
        "composition_name": composition_name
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
    parser = argparse.ArgumentParser(description="Trigger Remotion render on Cloud Run")
    parser.add_argument("--script_text", required=True, help="The script or content to render")
    parser.add_argument("--duration", required=True, help="Duration in frames (e.g. 900 for 30s at 30fps)")
    parser.add_argument("--composition", required=True, help="Target composition name (e.g. ExplainerVideo)")
    
    args = parser.parse_args()
    success = trigger_render(args.script_text, args.duration, args.composition)
    if not success:
        sys.exit(1)
