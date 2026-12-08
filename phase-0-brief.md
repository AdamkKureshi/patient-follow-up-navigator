# Patient Follow-Up Navigator · Project baseline

## Purpose

Help a patient turn an existing follow-up request into an appointment they can realistically attend. A recommendation can fit the availability and travel information supplied to the system, while the patient may know about transport or support that changes their choice.

Adam's TB patient-pathway work informs the focus on the handoff between referral and follow-up. This independent portfolio prototype applies the DEUS themes of mental models, intelligibility and agency to that handoff. Oldenburg's DEUS vacancy describes those themes in smart homes and pervasive computing. The patient-facing scheduling study is our proposed application and has no university affiliation. [Official vacancy](https://uol.de/en/job/research-associate-in-the-human-computer-interaction-group-1342)

## MVP and research question

Can a concise reason or a worked what-if improve a user's ability to predict a scheduling recommendation in a new scenario? Can the interface let them choose a workable alternative after they understand the suggestion?

Use one fictional follow-up request, two clinics and three slots per scenario. The patient can express availability and a preference for earlier care logistics or shorter travel, review the recommendation and select any eligible option. Appointment selection is simulated. Referral criteria, clinical urgency and care decisions are outside the scheduler's scope.

Compare recommendation only, recommendation with a concise reason, and the same reason with an engine-verified what-if. Prediction accuracy on a transfer scenario is the primary outcome. Capture confidence before reveal and the selected appointment afterward. Optional ratings of clarity and control are exploratory and unvalidated. The prototype can demonstrate that the task and measures work. Assessing actual attendance would require a separate study using attendance data.

The explanation design draws on [Lim, Dey and Avrahami (2009)](https://doi.org/10.1145/1518701.1519023). The distinction between understanding an action and choosing whether to follow it draws on [Lee and See (2004)](https://doi.org/10.1518/hfes.46.1.50_30392).

## Build and release

Use Streamlit, deterministic Python rules, JSON fixtures, session state and CSV export. Build and test the planner first, then the controlled research task and export. Use synthetic scenarios and records for the portfolio demo. Formal participant research requires a study protocol and appropriate ethical safeguards and approvals. Publication, deployment and the repository licence remain separate release decisions.

The [Operational Maturity Dashboard](https://github.com/AdamkKureshi/operational-maturity-dashboard) provides a precedent for separating the interface, rule engine and configuration. [Healthcare Workflow & Systems Mapping](https://github.com/AdamkKureshi/healthcare-workflow-systems-mapping) provides a precedent for documenting workflow assumptions and synthetic examples.

This baseline supersedes the smart-home scope. The existing local project folder is retained. The working repository name is patient-follow-up-navigator.
'

See the [model context and literature foundation](research-foundation.md) for the evidence and evaluation rationale.
