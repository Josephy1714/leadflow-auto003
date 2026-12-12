# AUTO-003 Implementation Notes

## Scope
A self-contained lead qualification draft for a fictional client. All data is synthetic. The browser application models the requested workflow without integrating real systems.

## Trigger and schema
The manual lead form is the primary trigger. Sample events demonstrate repeatable input. Required fields: name, email, company, budget, intent and employees. Validation rejects missing values, malformed email, negative/non-numeric budget, invalid employee count and unsupported intent values.

## Transformation and decision
Input strings are trimmed, email is normalized to lowercase, and numeric values are converted to numbers. The scoring policy is deterministic and additive:
- Budget >= USD 5,000: +30
- High purchase intent: +30
- Business email with company: +20
- Employees >= 10: +20
Scores are capped at 100. Qualified >=70; Needs review 40–69; Not qualified 0–39. Each result retains the reason list.

## Review queue
Qualified and Needs review records enter Pending review. The reviewer must explicitly approve or reject. The decision and timestamp are logged. The approval is a local simulation only; there is no downstream external action.

## Failure handling and idempotency
The workflow code includes a bounded three-attempt mock connector path. A simulated exhausted failure is logged and is not marked as completed, allowing the same event ID to be retried later. Successfully processed or rejected events are recorded against their event IDs; repeated completed IDs are ignored and logged. Invalid payloads are quarantined with validation reasons.

## Audit output
Execution logs include timestamp, event ID, event type, message and metadata such as score, rule evidence, retry count and external-action flag. Logs can be exported as JSON; lead records can be exported as CSV.

## Security and limitations
No credentials or secrets are required. No external network request is made by the workflow. Browser localStorage is single-browser, single-user demo persistence, not secure shared storage. The sample application is an assessment prototype, not a production CRM or multi-tenant SaaS service. Use synthetic data only.


## Workflow export
`workflow-spec.json` is the portable, machine-readable workflow definition. It records the trigger, input schema, validation and quarantine route, transformations, scoring rules, score-band routing, human approval gate, mock connector retry policy, idempotency rules, audit output and simulation-only safety boundary.
