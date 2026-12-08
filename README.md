# Patient Follow-Up Navigator

**[Try the live demo](https://patient-follow-up-navigator.streamlit.app/)**

A Streamlit portfolio prototype for studying how people **understand an automated recommendation and decide whether it works for them**. Inspired by my master's research on TB patient pathways in Pakistan, it models the step after a clinician requests follow-up and before a patient chooses an appointment.

## What to try

### 1. Planner

Select available days and prioritise the shortest journey or earliest appointment. Compare the recommendation with eligible alternatives and confirm a simulated choice.

![Planner showing availability, travel priority, and a suggested appointment](assets/planner.png)

### 2. Research demo

Choose a worked example with a recommendation alone, a concise reason, or a reason plus a scheduler-generated what-if. Then predict the outcome in a new scenario and rate your confidence before the app reveals the recommendation.

![Prediction task showing a new scenario and a confidence question](assets/research-prediction.png)

After the reveal, a family member offers a ride to Clinic B. Choose the appointment you would actually take and download the trial CSV. In the screenshot below, the visitor predicts Clinic A on **Monday**, the navigator suggests Clinic A on **Tuesday**, and the visitor ultimately chooses Clinic B on **Tuesday**. Those are three distinct values. To try a correct prediction followed by a different choice, predict Clinic A on Tuesday at 2 p.m. and then select Clinic B.

![Research result showing the prediction, system recommendation, confirmed choice and CSV download](assets/research-result.png)

### 3. Rescheduling demo

A fictional reminder brings the original booking back into view after a ride falls through. Review the Friday replacement and either keep the original appointment or confirm the simulated change.

![Rescheduling demo showing the original appointment and an available replacement](assets/rescheduling.png)

## What the research demo captures

The research CSV contains one row for the submitted trial. The planner and rescheduling walkthrough illustrate the interaction. The export comes from the research demo.

| What an evaluator can examine | Fields in the CSV | How to read them |
| --- | --- | --- |
| Explanation shown | `condition`, `example_id`, `transfer_id`, `rule_version` | Identify the format, scenarios and scheduler version. |
| Understanding and confidence | `prediction`, `engine_recommendation`, `prediction_correct`, `confidence`, `prediction_latency_ms` | Check whether the visitor correctly applied the rule on this item and how sure they were before reveal. Elapsed time can include pauses. |
| Final choice | `chosen_slot`, `choice_differs` | See which slot the visitor chose. Choice fields stay blank if exported before confirmation. |
| Experience of the interaction | `clarity_rating`, `control_rating` | Optional, exploratory self-reports. |
| Trial bookkeeping | `session_id`, `trial_id`, `submitted_at_utc` | Identify the trial and when the prediction was submitted. |

The prototype uses fictional appointments and deterministic scheduling rules. Research trials stay in session memory until downloaded. Format selection is manual, and a single transfer item illustrates the method. A comparative study would need assigned conditions and more scenarios. Assessing follow-up attendance would require a separate evaluation with real outcomes.

## My contribution and research background

I translated a service handoff from my **Healthcare Management and Innovation** field thesis into a scenario a visitor can try. My **Clinical Psychology** research informed how the demo measures prediction, confidence and perceived control as distinct outcomes. My **public-health implementation work** informed the division of responsibilities between the care team, scheduler and patient.

The [research foundation](research-foundation.md) maps the literature to design decisions. The [design specification](navigator-design.md) documents the rules and evaluation task.

## Run locally

From the repository folder with Python 3.11 or newer:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the URL printed by Streamlit and choose a module in the sidebar. Each module has its own instructions.

```powershell
python -m unittest -v
```
