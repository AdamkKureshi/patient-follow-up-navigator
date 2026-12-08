# Patient Follow-Up Navigator
## Model context and literature foundation

### Purpose and setting

A patient leaves an encounter with a follow-up request. To turn that request into a plan, they need an eligible appointment that fits both the clinic's capacity and their own circumstances. A date can satisfy the system's rules and still be impractical because of work, caregiving or transport. The design problem is how to make that recommendation understandable and easy to revise.

The prototype sits at one handoff in an outpatient referral pathway: **follow-up requested → eligible options presented → appointment selected → attendance**. It simulates the middle two steps. The patient is the primary user, with a caregiver potentially helping to plan transport. Clinic eligibility and slot inventory are fixed scenario inputs. The prototype uses fictional records and ends at simulated confirmation. Clinical urgency, diagnosis, treatment, real bookings and attendance tracking are outside this model.

Adam's TB patient-pathway work motivates the handoff. Published Pakistan TB pathway research also examines the alignment between care seeking and service availability. Its setting and research question differ from this scheduling experiment. The connection to Oldenburg's DEUS work is conceptual: both ask how people understand and retain agency around automated decisions. This project is independent of the university.

### What the evidence contributes

| Evidence | What it supports | Design implication and limit |
| --- | --- | --- |
| [Levesque, Harris & Russell (2013)](https://doi.org/10.1186/1475-9276-12-18), patient-centred access framework | Access depends on the interaction between service characteristics and people's abilities to seek, reach and engage with care. | Show available slots alongside the person's time and travel constraints. An offered slot is one step toward access. |
| [Fatima et al. (2017)](https://doi.org/10.1093/infdis/jix380), Pakistan TB patient-pathway analysis | National and provincial analyses examine how care-seeking patterns align with TB service availability. | Ground the Pakistan pathway context and require clinic eligibility before ranking. The study does not evaluate patient-facing scheduling or follow-up attendance. |
| [Parsons, Bryce & Atherton (2021), systematic review of missed general practice appointments](https://doi.org/10.3399/BJGP.2020.1017) | Work and family commitments, forgetting and transportation difficulties were commonly reported reasons in the included studies that described reasons. | Represent transport and scheduling conflicts in fictional scenarios. Do not transfer a pooled or reported missed-appointment rate to Punjab or infer an effect of the navigator. |
| [Dantas et al. (2018)](https://doi.org/10.1016/j.healthpol.2018.02.002), systematic review of appointment non-attendance | Non-attendance has been studied across settings with multiple associated factors. | Treat explanation as one interface intervention within a wider access problem. Attendance would need a separate study. |
| [Lim, Dey & Avrahami (2009)](https://doi.org/10.1145/1518701.1519023), controlled HCI experiment | Different explanations can be examined by showing system examples and then testing user understanding. | Compare explanation formats on a transfer task. Evidence from context-aware systems motivates the design without establishing effects in healthcare. |
| [Amershi et al. (2019)](https://doi.org/10.1145/3290605.3300233), human–AI interaction guidelines | People need ways to understand system actions and efficiently correct or dismiss them. | Show alternatives and allow preference revisions or a different selection. Apply the interaction principles to a deterministic scheduler. |
| [Hoffman et al. (2023)](https://doi.org/10.3389/fcomp.2023.1096257), measures for explainable AI | Explanation quality, mental models, satisfaction, trust and performance are distinct evaluation targets. | Score transfer prediction, record confidence separately and treat clarity and control ratings as exploratory. One correct item is limited evidence of broader understanding. |
| [Lee & See (2004)](https://doi.org/10.1518/hfes.46.1.50_30392), trust in automation review | Appropriate reliance depends on the automation and context. | Log whether the patient follows the suggestion. Interpret agreement alongside the task context and avoid treating acceptance as inherently better. |
| [University of Oldenburg, DEUS vacancy](https://uol.de/en/job/research-associate-in-the-human-computer-interaction-group-1342) | The research agenda concerns mental models, intelligibility and agency in smart homes and pervasive computing. | Provides the conceptual link for an independent healthcare prototype. It is an institutional description, distinct from the empirical literature above. |

This is a targeted narrative review for prototype design. It combines healthcare access and attendance evidence with HCI theory, experiments and evaluation guidance. It does not establish how common this exact referral handoff problem is locally or whether a comparable tool already exists.

### Model definition

| Component | Definition |
| --- | --- |
| Inputs | Fictional slot inventory, eligible clinics, available days, estimated journey time and a preference for earliest appointment or shortest journey. |
| Decision rule | Filter by clinic eligibility and availability. Rank eligible slots by the chosen preference, then the other criterion, then slot ID. Return the first result or a no-match state. |
| Explanation | Describe the rule applied. In the worked what-if, change one input and compute the alternative recommendation using the same scheduler. |
| Patient control | Keep eligible alternatives visible. Allow the user to update preferences or confirm a different eligible slot. |
| Information outside the model | A ride from a family member, changed work hours, journey cost and other constraints can affect choice. The fictional task introduces one such detail after prediction. |

The scheduler's recommendation is the highest-ranked eligible slot under the stated inputs. The model estimates neither attendance likelihood nor medical suitability.

### Research questions and evaluation

**Primary question.** Does a concise reason or a worked what-if help users predict the navigator's recommendation in a new scenario?

**Secondary question.** How do users exercise choice when new transport information makes another eligible appointment more practical?

Show the same worked example with either the recommendation alone, a concise reason, or that same reason plus a rule-generated what-if. Keep the slots, preferences, recommendation, controls and subsequent prompts constant. The example what-if changes the ranking preference. The transfer scenario changes availability and leaves two eligible slots, so choosing correctly requires using both the filter and ranking rule. Submit and lock the prediction and confidence before revealing the result. Give everyone the same family-ride information after reveal and record the selected slot separately.

| Measure | Operational definition | Interpretation |
| --- | --- | --- |
| Transfer prediction accuracy | Match the submitted prediction to the engine result, including no match when applicable. | Primary task outcome. A single correct response supplies limited evidence about the user's mental model. |
| Confidence | Self-rated certainty before feedback. | Compare descriptively with accuracy. One response per user cannot establish individual calibration. |
| Appointment choice | Confirmed slot and whether it differs from the recommendation. | Describes behaviour. A different choice can be reasonable. The event alone does not reveal the user's reason. |
| Perceived clarity and control | Optional post-task ratings. | Exploratory and unvalidated. Distinct from observed prediction and choice. |

Testable expectations are that explanations may improve transfer accuracy and that the worked what-if may add value beyond a concise reason. The longer presentation also varies in reading time and amount of detail. An observed difference would apply to that presentation as a whole. The demo can show that the workflow and data capture function. A future study would need piloted tasks, additional transfer items and a suitable assignment and analysis plan. Any claim about referral completion or no-shows would require a separate evaluation with real attendance data.

### Status

The local planner and scheduling engine are implemented. The research demo implements three manually selected explanation conditions, the prediction and choice task, and session-local CSV export. There are no participant results. Any future participant study requires an appropriate protocol and ethics review.
'
