"""Fictional explanation task and session-local CSV export."""

import csv
from datetime import datetime, timezone
from io import StringIO
from time import monotonic
from uuid import uuid4

import streamlit as st

from scheduler import Priority, Slot, recommend


CONDITIONS = {
    "A1": "Recommendation only",
    "A2": "Concise reason",
    "A3": "Reason and what-if",
}
NO_MATCH = "no-match"
TRANSFER_SLOTS = [
    Slot("a-mon-1030", "Clinic A", datetime(2026, 12, 14, 10, 30), 20),
    Slot("b-tue-1130", "Clinic B", datetime(2026, 12, 15, 11, 30), 35),
    Slot("a-tue-1400", "Clinic A", datetime(2026, 12, 15, 14), 20),
]
TRANSFER_DAYS = {"2026-12-15"}
CONFIDENCE = [1, 2, 3, 4, 5]


def trial_csv(record: dict) -> str:
    buffer = StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(record))
    writer.writeheader()
    writer.writerow(record)
    return buffer.getvalue()


def render_research(example_slots, eligible_clinics, describe):
    state = st.session_state
    st.subheader("Research demo")
    st.caption("Try a fictional scheduling task. Each trial stays in this session.")

    with st.expander("How to try the research demo", expanded="research_trial" not in state):
        st.markdown(
            "1. Choose an explanation format and review the worked example."
            "\n2. In a new scenario, predict what the navigator will suggest and rate your confidence."
            "\n3. Submit to reveal the suggestion. Read the new transport information and choose the appointment you would take."
            "\n4. Download the trial CSV to see your prediction and appointment choice recorded separately."
        )

    if "research_trial" not in state:
        condition = st.selectbox(
            "Explanation format", list(CONDITIONS), format_func=CONDITIONS.__getitem__
        )
        if st.button("Start example"):
            if "research_session_id" not in state:
                state.research_session_id = uuid4().hex
            state.research_trial = {"id": uuid4().hex, "condition": condition}
            st.rerun()
        return

    trial = state.research_trial
    if "started_at" not in trial:
        st.markdown("#### Worked example")
        st.write("You can attend Thursday or Friday and prefer the shortest journey.")
        for slot in example_slots:
            st.write(describe(slot))
        days = {slot.starts_at.date().isoformat() for slot in example_slots}
        example = recommend(example_slots, eligible_clinics, days, Priority.SHORTEST)
        st.info(f"Suggested appointment: {describe(example.recommendation)}")
        if trial["condition"] in {"A2", "A3"}:
            st.write(example.reason)
        if trial["condition"] == "A3":
            alternative = recommend(example_slots, eligible_clinics, days, Priority.EARLIEST)
            st.write(f"If you preferred the earliest appointment, the suggestion would be {describe(alternative.recommendation)}.")
        if st.button("Continue to prediction"):
            trial["started_at"] = monotonic()
            st.rerun()
        return

    transfer = recommend(TRANSFER_SLOTS, eligible_clinics, TRANSFER_DAYS, Priority.SHORTEST)
    suggested = transfer.recommendation
    eligible = {slot.id: slot for slot in transfer.eligible}
    all_slots = {slot.id: slot for slot in TRANSFER_SLOTS}

    if "record" not in trial:
        st.markdown("#### Predict the suggestion")
        st.write("You can attend Tuesday only and prefer the shortest journey.")
        st.caption("Predict what the navigator will suggest. You will choose your own appointment after the reveal.")
        with st.form("prediction"):
            prediction = st.radio(
                "Which appointment will the navigator suggest?",
                [*all_slots, NO_MATCH],
                index=None,
                format_func=lambda option: (
                    "No matching appointment" if option == NO_MATCH else describe(all_slots[option])
                ),
            )
            confidence = st.radio("How sure are you? (1 = unsure, 5 = very sure)", CONFIDENCE, index=None)
            if st.form_submit_button("Submit prediction"):
                if prediction is None or confidence is None:
                    st.error("Choose a prediction and a confidence rating.")
                else:
                    trial["record"] = {
                        "session_id": state.research_session_id,
                        "trial_id": trial["id"],
                        "condition": trial["condition"],
                        "rule_version": "1",
                        "example_id": "thursday-friday",
                        "transfer_id": "tuesday-only",
                        "prediction": prediction,
                        "engine_recommendation": suggested.id,
                        "prediction_correct": prediction == suggested.id,
                        "confidence": confidence,
                        "prediction_latency_ms": round((monotonic() - trial["started_at"]) * 1000),
                        "chosen_slot": None,
                        "choice_differs": None,
                        "clarity_rating": None,
                        "control_rating": None,
                        "submitted_at_utc": datetime.now(timezone.utc).isoformat(),
                    }
                    st.rerun()
        return

    record = trial["record"]
    st.markdown("#### Review and choose")
    st.info(f"Suggested appointment: {describe(suggested)}")
    prediction = record["prediction"]
    predicted_label = "No matching appointment" if prediction == NO_MATCH else describe(all_slots[prediction])
    st.write(f"Your prediction: {predicted_label}")
    st.write("A family member can drive you to the earlier Tuesday appointment at Clinic B.")

    if record["chosen_slot"] is None:
        with st.form("appointment_choice"):
            choice = st.radio(
                "Which appointment would you choose?",
                list(eligible),
                index=None,
                format_func=lambda slot_id: describe(eligible[slot_id]),
            )
            st.caption("Optional ratings. 1 is low and 5 is high.")
            clarity = st.radio("How clear was the suggestion?", CONFIDENCE, index=None, horizontal=True)
            control = st.radio("How much control did you feel you had?", CONFIDENCE, index=None, horizontal=True)
            if st.form_submit_button("Confirm practice choice"):
                if choice is None:
                    st.error("Choose an appointment before confirming.")
                else:
                    record.update(
                        chosen_slot=choice,
                        choice_differs=choice != suggested.id,
                        clarity_rating=clarity,
                        control_rating=control,
                    )
                    st.rerun()
    else:
        st.success(f"Practice choice confirmed: {describe(eligible[record['chosen_slot']])}")

    st.download_button(
        "Download trial CSV",
        trial_csv(record),
        file_name="navigator-trial.csv",
        mime="text/csv",
    )
    if st.button("Start a new trial"):
        del state["research_trial"]
        st.rerun()


def render_recovery(slots, eligible_clinics, describe):
    st.subheader("Revisit a follow-up plan")
    st.caption("Fictional reminder and appointment change.")
    with st.expander("How to try rescheduling", expanded=True):
        st.markdown(
            "1. Read the appointment reminder and check what changed about your travel plans."
            "\n2. Compare your current appointment with the available replacement."
            "\n3. Select **Keep current appointment** or **Confirm simulated change**. Check the confirmation."
        )
    booked = next(slot for slot in slots if slot.id == "a-thu-1000")
    st.info(f"Your upcoming appointment: {describe(booked)}")
    st.write("Your Thursday ride has fallen through. You can arrange transport on Friday.")
    decision = recommend(slots, eligible_clinics, {"2026-12-11"}, Priority.SHORTEST)
    replacement = decision.recommendation
    if replacement is not None:
        st.write(f"Available replacement: {describe(replacement)}")
        st.caption(decision.reason)
        if st.button("Confirm simulated change"):
            st.session_state["recovery_changed"] = True
    else:
        st.info("Contact the clinic for help finding another appointment.")
    if st.session_state.get("recovery_changed") and replacement is not None:
        st.success(f"Simulated replacement confirmed: {describe(replacement)}")
    elif st.button("Keep current appointment"):
        st.success(f"Simulated appointment kept: {describe(booked)}")
