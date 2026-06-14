"""
SetPoint — Validation Module
Mimir Logic LLC

Single source of truth for the safety rules that protect the operator.
Two jobs:
  1. validate_setpoints()  — runs ONCE at startup. Asserts every setpoint
     obeys the physical invariants. A bad data edit blows up here, in dev,
     instead of on the floor.
  2. check_short_feed()    — runtime guardrail shown in the UI. Fails CLOSED:
     missing data is treated as a risk, never silently passed.

Import and call validate_setpoints() at app startup. If it raises, do not
serve the app — the data is wrong.
"""

from __future__ import annotations


class SetpointDataError(Exception):
    """Raised when SETPOINTS data violates a physical invariant."""


def _ko_values(sp: dict) -> list:
    return [sp.get(f"die_ko_{i}_mm") for i in range(1, 5)]


def validate_entry(pn: str, sp: dict) -> list[str]:
    """Return a list of human-readable problems for one setpoint. Empty = clean."""
    errors: list[str] = []

    # --- Knockouts must strictly decrease ST1 > ST2 > ST3 > ST4 ---------
    kos = _ko_values(sp)
    if any(v is None for v in kos):
        errors.append(f"{pn}: missing one or more die_ko_*_mm values")
    elif not (kos[0] > kos[1] > kos[2] > kos[3]):
        errors.append(f"{pn}: KO not strictly decreasing across stations -> {kos}")

    # --- Feed must EXCEED stopper (else short-feed crash risk) ----------
    feed = sp.get("feed_mm")
    stopper = sp.get("stopper_mm")
    if feed is None or stopper is None:
        errors.append(f"{pn}: missing feed_mm or stopper_mm")
    elif feed <= stopper:
        errors.append(
            f"{pn}: feed ({feed}) must exceed stopper ({stopper}) — short-feed risk"
        )

    # --- Cutoff should be longer than finished length (sanity) ----------
    oal = sp.get("oal_in")
    cutoff = sp.get("cutoff_in")
    if oal is not None and cutoff is not None and cutoff <= oal:
        errors.append(f"{pn}: cutoff ({cutoff}) should be longer than OAL ({oal})")

    return errors


def validate_setpoints(setpoints: dict) -> None:
    """
    Validate every setpoint. Collect ALL problems and raise once, so a single
    run surfaces every bad row instead of stopping at the first.
    """
    all_errors: list[str] = []
    for pn, sp in setpoints.items():
        all_errors.extend(validate_entry(pn, sp))

    if all_errors:
        joined = "\n  - ".join(all_errors)
        raise SetpointDataError(
            f"{len(all_errors)} setpoint invariant violation(s):\n  - {joined}"
        )


def check_short_feed(sp: dict) -> bool:
    """
    Runtime guardrail for the UI banner.
    Returns True if a short-feed risk exists.

    Fails CLOSED: if feed or stopper is missing, treat it as a risk and warn.
    A safety check must never report 'safe' on absent data.
    """
    feed = sp.get("feed_mm")
    stopper = sp.get("stopper_mm")
    if feed is None or stopper is None:
        return True
    return feed <= stopper
