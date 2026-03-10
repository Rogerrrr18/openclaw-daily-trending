---
name: docx-comment-reviser
description: Add revision suggestions to Word (.docx) files as comments (批注) instead of editing body text. Use when the user asks to modify/review a manuscript in comment mode, asks for tracked suggestions in comments, or wants section-by-section replacement text attached to headings.
---

# Docx Comment Reviser

Use this skill to deliver manuscript edits as **comments** at target headings.

## Workflow

1. Confirm target file path and create a timestamped backup in the same folder.
2. Prepare comment payloads (heading -> comment text).
3. Run `scripts/add_comments_from_json.ps1` with:
   - `-SourcePath` original docx
   - `-OutputPath` new docx path
   - `-CommentsJsonPath` JSON file containing heading/comment pairs
4. Report output file path and backup path.

## Comment payload format

Create a UTF-8 JSON array:

```json
[
  {
    "heading": "1.3 Catalytic Performance Evaluation",
    "comment": "【1.3 建议替换稿】..."
  }
]
```

Rules:
- Match heading text exactly when possible.
- Put full replacement draft inside the comment body.
- Do not overwrite original content unless explicitly requested.

## Execution notes

- Ensure Word documents are closed before running.
- If COM open fails, copy source to workspace and run against the workspace copy, then copy result back.
- Keep author-visible response concise: what changed + where output is saved.
