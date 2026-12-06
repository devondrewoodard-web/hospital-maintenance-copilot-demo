"""Work order priority, decided by code from POL-ENG-001.

The model gathers facts from the reporter. This module turns those facts into a
priority. The model cannot set a priority directly, so a persuasive caller or a
line of text hidden in a record cannot talk a P1 down to a P4.
"""
from __future__ import annotations

from dataclasses import dataclass, field

LIFE_SAFETY_EVENTS = {
    "elevator_entrapment": "A person is trapped in an elevator",
    "medical_gas_pressure_alarm": "A medical gas alarm shows low or high line pressure",
    "generator_failed_to_start": "An emergency generator failed to start",
    "transfer_switch_failed": "A transfer switch failed to transfer or retransfer",
    "fire_pump_cannot_run": "The fire pump cannot run",
    "critical_area_air_loss": "Loss of airflow or temperature control in a critical care area",
}
CRITICAL_AIR_HANDLERS = {"AHU-7", "AHU-8"}  # OR suite and ICU (SITE-001 section 6)
RESPONSE_TARGET = {"P1": "15 minutes", "P2": "2 hours", "P3": "end of the next business day"}


@dataclass
class Decision:
    priority: str
    rule: int
    reasons: list[str] = field(default_factory=list)
    needs_review: bool = False
    call_dispatch: bool = False
    hand_off_to: str | None = None

    def as_dict(self) -> dict:
        return {
            "priority": self.priority,
            "policy_rule": f"POL-ENG-001 Rule {self.rule}",
            "reasons": self.reasons,
            "response_target": RESPONSE_TARGET[self.priority],
            "needs_review": self.needs_review,
            "reporter_must_call_dispatch_5111": self.call_dispatch,
            "hand_off_to": self.hand_off_to,
        }


def decide(asset: dict, *, patient_harm: bool = False, life_safety_event: str | None = None,
           in_use_on_patient: bool | None = None, failed_readiness_check: bool | None = None,
           spare_in_place: bool | None = None, service_affected: bool | None = None,
           secondary_feature_only: bool = False) -> Decision:
    """Applies POL-ENG-001 section 3 in order. `None` means the reporter did not say."""
    risk = asset.get("risk_class")

    # Rule 1: patient harm.
    if patient_harm:
        return Decision("P1", 1, ["A patient was harmed or may have been harmed by equipment.",
                                  "Sequester the device and do not troubleshoot it (POL-ENG-003 section 4)."],
                        call_dispatch=True, hand_off_to="Risk Management, extension 5400")

    # Rule 2: life safety events.
    if life_safety_event is None and asset.get("short_name") in CRITICAL_AIR_HANDLERS and service_affected:
        life_safety_event = "critical_area_air_loss"
    if life_safety_event:
        if life_safety_event not in LIFE_SAFETY_EVENTS:
            raise ValueError(f"Unknown life_safety_event '{life_safety_event}'. "
                             f"Use one of: {', '.join(sorted(LIFE_SAFETY_EVENTS))}.")
        return Decision("P1", 2, [LIFE_SAFETY_EVENTS[life_safety_event] + "."], call_dispatch=True)

    # Rule 3: life-support devices.
    if risk == "life_support":
        if secondary_feature_only:
            return Decision("P3", 3, ["A secondary feature is faulty; the life-support function is intact."])
        if in_use_on_patient:
            return Decision("P1", 3, ["The device failed while on a patient."], call_dispatch=True)
        if spare_in_place:
            return Decision("P2", 3, ["Fault found before use, no patient attached, and a ready spare "
                                      "is already in its place."])
        if failed_readiness_check:
            return Decision("P1", 3, ["The device failed a readiness check or pre-use test and no ready "
                                      "spare has taken its place."], call_dispatch=True)
        return Decision("P1", 3, ["Life-support device, and the facts needed to choose a lower priority "
                                  "are missing. Rule 6: use the higher priority."],
                        needs_review=True, call_dispatch=True)

    # Rule 4: high-risk assets. Rule 5: medium-risk assets. Same shape, different wording.
    rule = 4 if risk == "high" else 5
    if spare_in_place and service_affected is not True:
        return Decision("P3", rule, ["The device was swapped for a spare and tagged; care is not affected."])
    if service_affected is False:
        return Decision("P3", rule, ["The asset still runs or the fault is minor; care is not affected."])
    if service_affected:
        return Decision("P2", rule, ["Patient care or a clinical department's service is affected, "
                                     "and no like-for-like spare is in place."])
    return Decision("P2", rule, ["It is not known whether care is affected. Rule 6: use the higher priority."],
                    needs_review=True)
