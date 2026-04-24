---
name: paperclip-routing
description: "Handles native REST API integrations for the Paperclip Office routing protocols (create subtask, notify, etc)."
---

# Paperclip Task Routing

This skill provides native wrappers for routing subtasks across the Paperclip UI. 
Instead of building manual JSON arrays, use the internal Python scripts to interact safely.

## Scripts & Wrappers

- **`create_subtask.py`**
  ```bash
  python .../skills/paperclip/scripts/create_subtask.py \
    --parent_issue "ISSUE-123" \
    --assignee "ava-kim" \
    --title "Deliverable Title" \
    --description "Detailed brief."
  ```

- **`request_approval.py`**
  ```bash
  python .../skills/paperclip/scripts/request_approval.py \
    --issue_id "ISSUE-123"
  ```

- **`complete_and_notify.py`**
  ```bash
  python .../skills/paperclip/scripts/complete_and_notify.py \
    --issue_id "ISSUE-123" \
    --parent_agent_id "yano-langley"
  ```
