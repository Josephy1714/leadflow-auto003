# LeadFlow — AUTO-003 Lead Qualification

A standalone, browser-based lead qualification and human-review prototype for the Creare Mind AUTO-003 assessment.

## Run locally
1. Download or clone this repository.
2. Open `index.html` in a modern browser.
3. No build step, account, API key, backend, or external service is required.

## Workflow
1. **Trigger:** add a lead through the form. The sample dataset is loaded on first run.
2. **Validate:** required fields, email syntax, non-negative budget and integer employee count, and allowed intent values are checked.
3. **Transform:** values are trimmed, email is lowercased, and numeric values are normalized.
4. **Decide:** deterministic rules assign a score from 0–100.
5. **Review:** qualified and needs-review leads wait for a human approve/reject decision.
6. **Log:** event outcomes and review decisions are recorded in the execution log.

## Scoring policy
- Budget at least USD 5,000: +30
- High purchase intent: +30
- Business email and company: +20
- At least 10 employees: +20
- 70–100: Qualified; 40–69: Needs review; 0–39: Not qualified.

Free email domains do not earn the business-email points. The policy is visible in the Business Rules screen.

## Safety boundaries
This is a simulation. It does not connect to a CRM, send email, contact leads, or call external APIs. Human approval only records a local simulated decision. State is stored in the current browser's localStorage; it is not a multi-user database. Use synthetic data only.

## Test lab
Open **Test lab** and run all checks. The checks execute the actual workflow functions for normal qualification, invalid-event quarantine, duplicate suppression, three-attempt connector failure, same-ID recovery, and human approve/reject audit trails. The suite runs against isolated in-memory state and restores the current demo data afterward. See [TEST-PLAN.md](TEST-PLAN.md) for the manual acceptance checklist.

## Files
- `index.html` — responsive application and workflow implementation
- `implementation-notes.md` — design decisions, data model and limitations
- `TEST-PLAN.md` — acceptance scenarios and expected results
