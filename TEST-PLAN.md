# AUTO-003 Acceptance Test Plan

Run the built-in Test Lab, then perform the manual scenarios below in a fresh browser profile if repeatable evidence is needed.

| Scenario | Input/action | Expected result |
|---|---|---|
| Normal event | Submit valid lead with $8,000 budget, High intent, business email, 12 employees | Score 100; Qualified; Pending review; log entry created |
| Review band | Submit valid lead with $2,000 budget, High intent, free email, 2 employees | Score 30; Not qualified. (Use $5,000 + Medium intent + business email for 50 and Needs review.) |
| Invalid event | Submit malformed email or negative budget | Rejected; quarantined; validation reason logged |
| Duplicate event | Submit same event ID twice through the workflow test harness | Second event is ignored and DUPLICATE logged |
| Connector failure | Run simulated failure path | Exactly three attempts; failure logged; no external action |
| Recovery | Re-run a fresh event after a simulated failure | Fresh event can be processed; success logged |
| Human approval | Approve a pending qualified lead | Review status changes to Approved; reviewer action logged; no outbound call |
| Human rejection | Reject a pending review lead | Review status changes to Rejected; reviewer action logged; no outbound call |

## Evidence checklist
- Capture Overview with populated sample metrics.
- Capture Review Queue showing pending decisions.
- Capture Business Rules with scoring thresholds.
- Capture Execution Logs after normal and invalid events.
- Capture Test Lab results.
- Confirm the public deployment opens in a private/incognito browser without signing in.
