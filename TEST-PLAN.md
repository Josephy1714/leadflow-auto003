# AUTO-003 Acceptance Test Plan

Run the built-in Test Lab, which exercises the real workflow processing, quarantine, duplicate, retry/recovery and review functions against isolated in-memory state. Then perform the manual scenarios below in a fresh browser profile if repeatable evidence is needed.

| Scenario | Input/action | Expected result |
|---|---|---|
| Normal event | Submit valid lead with $8,000 budget, High intent, business email, 12 employees | Score 100; Qualified; Pending review; log entry created |
| Review band | Submit valid lead with $5,000 budget, Medium intent, business email and 0 employees | Score 50; Needs review; Pending review; log entry created |
| Invalid event | Submit malformed email or negative budget | Rejected; quarantined; validation reason logged |
| Duplicate event | Process the same event ID twice | First event is processed; second is ignored and DUPLICATE logged |
| Connector failure | Run `processEvent(event, { simulateFailure: true })` | Exactly three attempts; CONNECTOR_FAILED logged; event is not marked complete; no external action |
| Recovery | Retry the same event ID without simulated failure | Event is processed successfully; PROCESSED logged |
| Human approval | Approve a pending qualified lead | Review status changes to Approved; reviewer action logged; no outbound call |
| Human rejection | Reject a pending review lead | Review status changes to Rejected; reviewer action logged; no outbound call |

## Evidence checklist
- Capture Overview with populated sample metrics.
- Capture Review Queue showing pending decisions.
- Capture Business Rules with scoring thresholds.
- Capture Execution Logs after normal and invalid events.
- Capture Test Lab results.
- Confirm the public deployment opens in a private/incognito browser without signing in.
