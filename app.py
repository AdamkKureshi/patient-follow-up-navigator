"""Streamlit entry point for the patient planner."""

import json
from datetime import date, datetime
from pathlib import Path

import streamlit as st

from research import render_recovery, render_research
from scheduler import Priority, Slot, recommend


def clear_selection() -> None:
    st.session_state.pop("selected_slot", None)
    st.session_state.pop("confirmed_slot", None)


def clear_confirmation() -> None:
    st.session_state.pop("confirmed_slot", None)


def describe(slot: Slot) -> str:
    day = slot.starts_at.strftime("%A")
    time = slot.starts_at.strftime("%I:%M %p").lstrip("0")
    return f"{slot.clinic} · {day}, {time} · {slot.travel_minutes} min estimated travel"


st.set_page_config(page_title="Patient Follow-Up Navigator")
st.title("Patient Follow-Up Navigator")
st.caption("Practice planning a follow-up with fictional clinics and appointments.")

fixture_path = Path(__file__).with_name("scenarios.json")
fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
slots = [
    Slot(
        id=record["id"],
        clinic=record["clinic"],
        starts_at=datetime.fromisoformat(record["starts_at"]),
        travel_minutes=record["travel_minutes"],
    )
    for record in fixture["slots"]
]

st.sidebar.caption("Choose a module to try a different part of the follow-up journey.")
mode = st.sidebar.radio("Mode", ["Planner", "Research demo", "Rescheduling demo"])
if mode == "Research demo":
    render_research(slots, set(fixture["eligible_clinics"]), describe)
    st.stop()


if mode == "Rescheduling demo":
    render_recovery(slots, set(fixture["eligible_clinics"]), describe)
    st.stop()

with st.expander("How to use the planner", expanded=True):
    st.markdown(
        "1. Select the days you can attend and choose what matters most to you."
        "\n2. Review the suggested slot, its reason, and the other available slots."
        "\n3. Choose any available slot and select **Confirm simulated selection**."
    )

days = sorted({slot.starts_at.date().isoformat() for slot in slots})
available_days = st.multiselect(
    "Which days can you attend?",
    days,
    default=days,
    format_func=lambda day: date.fromisoformat(day).strftime("%A, %d %B"),
    on_change=clear_selection,
)
priority = st.radio("What matters most to you?", [Priority.SHORTEST, Priority.EARLIEST], on_change=clear_selection)

decision = recommend(slots, set(fixture["eligible_clinics"]), set(available_days), priority)
suggested = decision.recommendation

if suggested is None:
    st.info("No appointment matches your available days. Choose another day to see available slots.")
else:
    st.subheader("Suggested appointment")
    st.write(describe(suggested))
    st.caption(decision.reason)

    eligible_by_id = {slot.id: slot for slot in decision.eligible}
    selected_id = st.radio(
        "Choose an appointment",
        options=list(eligible_by_id),
        index=None,
        format_func=lambda slot_id: describe(eligible_by_id[slot_id]),
        key="selected_slot",
        on_change=clear_confirmation,
    )
    if st.button("Confirm simulated selection", disabled=selected_id is None):
        st.session_state["confirmed_slot"] = selected_id

    confirmed_id = st.session_state.get("confirmed_slot")
    if confirmed_id in eligible_by_id:
        st.success(f"Practice selection confirmed: {describe(eligible_by_id[confirmed_id])}")
