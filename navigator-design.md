# Patient Follow-Up Navigator · Phase 1 design

## Users and requirements

The primary user is a patient who has an existing follow-up request and needs to coordinate time and travel. A family member may help the patient arrange transport. The portfolio reviewer can try the planner or complete a scripted research task. Both use fictional referrals and appointment slots.

| ID | Requirement | Acceptance check |
| --- | --- | --- |
| NAV-01 | Enter available days and prioritise earliest appointment or shortest estimated travel. | Changing either input recalculates the recommendation. |
| NAV-02 | Review the recommendation and eligible alternatives. | Each slot shows clinic, day, time and estimated travel. |
| NAV-03 | Choose a recommendation or an eligible alternative and confirm the simulated selection. | Selection is reversible before confirmation. A preference edit clears an invalid pending selection. |
| NAV-04 | Recover when no slot matches availability. | Show the empty state and a route back to edit preferences. |
| RES-01 | Compare three explanation presentations on the same example. | Scenario, rule result, controls and available options match across conditions. |
| RES-02 | Record a prediction and confidence before reveal, then capture the appointment choice. | Prediction is locked on submission and stored separately from choice. |
| RES-03 | Export session-local research data. | One export row per submitted trial, with empty choice fields if the user exports before choosing. |

## Screen flow

```mermaid
flowchart TD
    H["Start"] --> P["Plan a follow-up"]
    H --> D["Try research task"]
    P --> I["Set availability and priority"]
    I --> V["Review recommendation and alternatives"]
    V --> I
    V --> S["Confirm simulated selection"]
    D --> E["View worked example"]
    E --> T["Predict new recommendation"]
    T --> R["Reveal and choose"]
    R --> C["Download CSV"]
```

| Screen | Content | Controls |
| --- | --- | --- |
| Start | Existing follow-up request and brief description of fictional data | Plan a follow-up, Try research task |
| Planner | Available days, priority, recommended slot and eligible alternatives | Change availability or priority, select slot, confirm |
| Example | Appointment options, fixed preferences and condition-specific explanation | Continue |
| Prediction | New scenario, its inputs and eligible options | Choose predicted slot or no match, rate confidence, submit |
| Reveal and choose | Recommendation, user's prediction, available alternatives and simulated transport context | Choose a slot, confirm, optionally rate clarity and control, download CSV |

Use a single column and show clinic, time and travel together on every slot. Identify the recommendation with text. Keep the reason below it and the alternatives immediately after it. Show a confirmation summary with clinic and time. In the planner, offer a concise explanation by default. Research mode locks example and transfer inputs through prediction submission.

## Scheduling rules

1. Filter slots to the clinics eligible for the fictional request and to the patient's available days.
2. For earliest appointment, sort by appointment time, then travel minutes. For shortest journey, sort by travel minutes, then appointment time. Use slot ID as the final tie-breaker.
3. Return the first slot with its reason and eligible alternatives. Return no match if the list is empty.
4. For an A3 what-if, change one input, rerun the same rule and render the computed result.

| Fixture | Inputs | Expected output |
| --- | --- | --- |
| Worked example | Clinic A Thu 10:00, 20 min. Clinic B Thu 09:00 and Fri 11:00, both 35 min. Patient available Thu/Fri and prioritises shortest travel. | Clinic A Thu 10:00 |
| What-if | Same fixture, switch priority to earliest appointment. | Clinic B Thu 09:00 |
| Transfer | Clinic A Mon 10:30 and Tue 14:00, both 20 min. Clinic B Tue 11:30, 35 min. Patient available Tuesday and prioritises shortest travel. | Clinic A Tue 14:00 |
| No match | Worked example slots with Saturday availability. | No match |

For the transfer task, show all three candidate slots grouped by availability and allow all three slot IDs and no match as prediction answers. Allow appointment choices only from the eligible list after reveal. After revealing the recommendation, introduce the same scripted context in each condition: a family member can provide a ride to the earlier Tuesday appointment at Clinic B. Keep the original system recommendation visible and invite the patient to choose either eligible slot.

## Research protocol and logging

For local demonstrations, choose A1, A2 or A3 at the start and lock it for the trial. A1 displays the recommendation, A2 adds a concise reason, and A3 adds a what-if about a changed scheduling priority. The transfer task changes availability. Show identical post-prediction feedback across conditions. Keep the runnable planner independent of the experimental flow.

Use prediction accuracy as a narrow indicator of mental model alignment. Capture confidence on a 1–5 scale before reveal. Use optional 1–5 ratings for clarity and perceived control after choice. Keep denominators explicit in any summaries. Treat a different choice as a behavioural observation. The prototype cannot infer the participant's motive from the choice alone. One transfer item supports a demonstration. A later study would need additional items because one response provides limited evidence about how well someone can generalise the decision rule.

CSV fields include session_id, trial_id, condition, rule_version, example_id, transfer_id, prediction, engine_recommendation, prediction_correct, confidence, prediction_latency_ms, chosen_slot, choice_differs, clarity_rating, control_rating and submitted_at_utc. Use session state to prevent duplicate submissions on reruns. Generate records from synthetic inputs for shared examples and omit identifying information.

## Implementation and checks

Keep app.py responsible for navigation and rendering, scheduler.py for pure recommendation and counterfactual logic, research.py for trial state and export, and a JSON fixture file for scenarios. Verify both rankings, ties, empty results, stable recommendations across conditions, prediction locking, eligible-only choices, CSV round-tripping and session reset. A local Streamlit walkthrough should exercise both entry points before portfolio release.
'

See the [model context and literature foundation](research-foundation.md) for the evidence and evaluation rationale.
