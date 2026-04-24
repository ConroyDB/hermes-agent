---
name: content-factory
description: "Airtable Content Factory submissions pipeline. Handles the submit_for_approval and get_submission_status requests natively."
---

# Content Factory Submissions

This skill encapsulates the messy Airtable base details.

## Usage
Simply use the included python script to submit any deliverable for Conroy's approval.

```bash
python /Users/conroybrowne/Sovereign_OS/hermes-agent/skills/content-factory/scripts/submit.py \
  --title "Campaign Name — Format" \
  --agent "Your Full Name" \
  --type "Copy" \
  --summary "One-line description" \
  --content_body "Full content here" \
  --priority "🔴 Urgent"
```

## Available Scripts
- `submit.py` - Submit a new record for approval.
- `status.py` - Check the status (`✅ Approved` or `🔄 Needs Revision`) of a specific `record_id`.
