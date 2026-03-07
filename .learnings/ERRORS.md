## [ERR-20260306-001] openclaw-cron-run-exec-failure

**Logged**: 2026-03-06T14:43:57+08:00
**Priority**: medium
**Status**: pending
**Area**: infra

### Summary
Scheduled reminder execution reported `Exec failed (delta-oc, code 1)` while trying to run the cron-triggered workflow.

### Error
```
Exec failed (delta-oc, code 1)
```

### Context
- Operation attempted: run scheduled reminder job for daily OpenClaw Top3 internet/social-media research output.
- Trigger type: cron-event scheduled reminder.
- Constraints: reminder should be handled internally and not relayed unless requested.

### Suggested Fix
- Avoid relying on long-running foreground `exec` for cron-run validation.
- Prefer checking `openclaw cron runs --id <jobId>` for run outcomes after trigger.
- Keep reminder handling non-blocking; if execution fails, retry once and inspect gateway logs/status.

### Metadata
- Reproducible: unknown
- Related Files: .learnings/ERRORS.md

---
