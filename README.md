# LeadFlow — AUTO-003 Lead Qualification Draft

**Assessment:** Creare Mind · AI Automations · Individual Assignment AUTO-003  
**Author:** Joseph Ombati  
**Application:** [Live prototype](https://leadflow-auto003-app.vercel.app)  
**Repository:** [Josephy1714/leadflow-auto003](https://github.com/Josephy1714/leadflow-auto003)

## 1. Project overview

LeadFlow is a standalone browser prototype that demonstrates a lead-qualification workflow for a fictional client. It accepts synthetic lead events, validates and normalizes their data, applies a transparent scoring policy, routes records to the appropriate outcome, requires a human decision for reviewable leads, and records execution results.

The implementation is intentionally limited to a simulated environment. It does not connect to a real CRM, send email, contact leads, or make external API calls.

## 2. Run the application

1. Clone or download this repository.
2. Open `index.html` in a modern browser.
3. The prototype runs without a build step, account, API key, backend, or external service.

The application uses browser `localStorage` for demo persistence. Data is local to the browser profile.

## 3. Workflow

1. **Trigger:** a lead is submitted through the manual form or loaded from synthetic sample data.
2. **Validation:** required fields, email format, budget, employee count, and allowed intent values are checked.
3. **Transformation:** strings are trimmed, email is lowercased, and numeric values are normalized.
4. **Decision:** a deterministic scoring policy assigns a score from 0 to 100.
5. **Routing:** the score determines whether the lead is Qualified, Needs review, or Not qualified.
6. **Human review:** Qualified and Needs review leads wait for an explicit approve/reject decision.
7. **Audit output:** processing, review, quarantine, duplicate, and failure events are written to the local execution log.

## 4. Qualification rules

| Rule | Points |
|---|---:|
| Budget is at least USD 5,000 | 30 |
| Purchase intent is High | 30 |
| Business email and company are provided | 20 |
| Employee count is at least 10 | 20 |
| **Maximum** | **100** |

| Score | Result |
|---|---|
| 70–100 | Qualified |
| 40–69 | Needs review |
| 0–39 | Not qualified |

The Business Rules view in the application displays the same policy. Free email domains do not earn the business-email points.

## 5. Error handling and repeat events

- Invalid records are quarantined with their validation reasons.
- The mock connector has a bounded maximum of three attempts.
- An exhausted simulated failure is logged and is not marked as completed, so the same event ID can be retried.
- Completed event IDs are treated as duplicates on repeat submission and are logged rather than processed again.
- Human review decisions are recorded locally. Approval does not initiate an external action.

## 6. Repository map

| Path | Purpose |
|---|---|
| `index.html` | Browser application and workflow implementation |
| `implementation-notes.md` | Design, data model, processing details, and limitations |
| `workflow-spec.json` | Portable machine-readable workflow description |
| `TEST-PLAN.md` | Acceptance scenarios and expected results |
| `scripts/` | Browser evidence and presentation-generation scripts |
| `evidence/` | Captured application screenshots |
| `.github/workflows/` | Automated build and evidence workflow |
| `AUTO-003-LeadFlow-Presentation.pptx` | PowerPoint currently stored in the repository |

## 7. Documentation and assessment files

- [Submission guide and deliverable register](SUBMISSION.md)
- [Implementation notes](implementation-notes.md)
- [Workflow specification](workflow-spec.json)
- [Acceptance test plan](TEST-PLAN.md)
- [Evidence screenshots](evidence/screenshots/)
- [PowerPoint currently in the repository](AUTO-003-LeadFlow-Presentation.pptx)

**Presentation version note:** the PowerPoint currently committed above is the earlier deck. A revised student-style presentation was prepared separately, but it has not yet replaced the repository copy. A PDF of that revised deck is also not currently committed. See [SUBMISSION.md](SUBMISSION.md) for the exact handoff status. Do not assume the repository PowerPoint is the revised version.

## 8. Verification record

The project documentation records the browser acceptance suite as 7/7 passed and a responsive sweep across 21 viewport/view combinations at 390 px, 768 px, and 1440 px, with no horizontal overflow and no uncaught JavaScript errors in that run. See [TEST-PLAN.md](TEST-PLAN.md) for the scenarios and scope.

These are implementation test results, not an assessment grade or a claim of lecturer approval.

## 9. Limitations

- Browser-local persistence only; no shared database.
- No user authentication or multi-user access control.
- Mock connector only; no real external integration.
- Synthetic demonstration data only.
- This is an assessment prototype, not a production CRM or production SaaS service.

## 10. Live demonstration

[Open the deployed LeadFlow prototype](https://leadflow-auto003-app.vercel.app)
