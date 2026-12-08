"""Deterministic ranking for fictional follow-up appointments."""

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class Priority(StrEnum):
    EARLIEST = "Earliest appointment"
    SHORTEST = "Shortest journey"


@dataclass(frozen=True)
class Slot:
    id: str
    clinic: str
    starts_at: datetime
    travel_minutes: int


@dataclass(frozen=True)
class Decision:
    eligible: tuple[Slot, ...]
    reason: str

    @property
    def recommendation(self) -> Slot | None:
        return self.eligible[0] if self.eligible else None


def recommend(
    slots: list[Slot],
    eligible_clinics: set[str],
    available_days: set[str],
    priority: Priority,
) -> Decision:
    eligible = [
        slot
        for slot in slots
        if slot.clinic in eligible_clinics
        and slot.starts_at.date().isoformat() in available_days
    ]
    if not eligible:
        return Decision((), "No appointment matches your available days.")

    if priority == Priority.EARLIEST:
        eligible.sort(key=lambda slot: (slot.starts_at, slot.travel_minutes, slot.id))
        reason = "This is the earliest appointment on a day you can attend."
        if len(eligible) > 1 and eligible[0].starts_at == eligible[1].starts_at:
            reason += " Estimated travel time is used to break ties."
    elif priority == Priority.SHORTEST:
        eligible.sort(key=lambda slot: (slot.travel_minutes, slot.starts_at, slot.id))
        reason = "This appointment has the shortest estimated journey on a day you can attend."
        if len(eligible) > 1 and eligible[0].travel_minutes == eligible[1].travel_minutes:
            reason += " The earlier appointment is preferred when travel times tie."
    else:
        raise ValueError(f"Unsupported scheduling priority: {priority}")

    return Decision(tuple(eligible), reason)
