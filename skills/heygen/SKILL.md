---
name: heygen-video-agent
description: "Generates Avatar Video using HeyGen's v3 Video Agent API. Use this skill when asked to create a video using Julie McCoy's avatar or any other configured HeyGen avatar. Includes the API key securely. Bypasses the old v2 endpoints."
---

# HeyGen Video Agent Pipeline

This skill allows you to generate avatar videos directly using the HeyGen API (v3).

## The v3 Endpoint

This skill replaces the old v2 `video.generate` endpoint. We now use the specialized `https://api.heygen.com/v3/video-agents` endpoint. 

The required payload parameters are:
- `prompt` (The script the avatar will speak)
- `avatar_id`
- `voice_id`

## Usage Instructions

There are two separate endpoints baked into your helper scripts depending on what you need:

### 1. Static Avatar Videos (`/v3/videos`)
Use this for pre-rendered, one-way avatar videos where you have an exact script.

```bash
python /Users/conroybrowne/Sovereign_OS/hermes-agent/skills/heygen/scripts/generate_static_video.py \
  --script "Your final polished script goes here." \
  --avatar_id "your-avatar-id" \
  --voice_id "your-voice-id"
```

### 2. Video Agents (`/v3/video-agents`)
Use this when you are generating dynamic, conversational video agents using a prompt.

```bash
python /Users/conroybrowne/Sovereign_OS/hermes-agent/skills/heygen/scripts/generate_v3.py \
  --prompt "You are a customer service rep..." \
  --avatar_id "your-avatar-id" \
  --voice_id "your-voice-id"
```

## Polling for Status

Once you have the `task_id` from the creation step, you will need to poll the API to get the final `.mp4` URL using the standard HeyGen workflow.

(Note: You can implement polling natively in Python as needed using the `x-api-key` header.)

## Dependencies
- `requests` must be installed.
