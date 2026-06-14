"""
Tests for validation.py — startup invariants and runtime guardrail.
All tests run without any external dependencies or API keys.
"""

import pytest
from validation import SetpointDataError, validate_setpoints, check_short_feed


# ── Minimal valid setpoint fixture ───────────────────────────────────────────

def make_sp(**overrides):
    """Return a valid setpoint dict, with optional field overrides."""
    sp = {
        "description": "Test Part",
        "family": "MM-375-WS",
        "oal_in": 2.000,
        "wire_dia_mm": 9.53,
        "cutoff_in": 2.132,
        "die_ko_1_mm": 113.6,
        "die_ko_2_mm": 103.0,
        "die_ko_3_mm": 80.4,
        "die_ko_4_mm": 50.8,
        "stopper_mm": 55.8,
        "feed_mm": 59.8,
        "notes": "",
    }
    sp.update(overrides)
    return sp


# ── validate_setpoints: happy path ───────────────────────────────────────────

def test_valid_data_passes():
    setpoints = {"MM-375-200-WS": make_sp()}
    validate_setpoints(setpoints)  # must not raise


def test_multiple_valid_parts_pass():
    setpoints = {
        "MM-375-200-WS": make_sp(),
        "MM-500-300-WS": make_sp(
            die_ko_1_mm=172.4, die_ko_2_mm=157.6,
            die_ko_3_mm=124.4, die_ko_4_mm=76.2,
            stopper_mm=83.0, feed_mm=88.8,
            oal_in=3.000, cutoff_in=3.170,
        ),
    }
    validate_setpoints(setpoints)


# ── validate_setpoints: KO invariant ─────────────────────────────────────────

def test_ko_not_decreasing_raises():
    sp = make_sp(die_ko_1_mm=50.0, die_ko_2_mm=80.0)  # ST2 > ST1 — wrong
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "KO not strictly decreasing" in str(exc_info.value)


def test_ko_equal_stations_raises():
    sp = make_sp(die_ko_2_mm=113.6)  # ST1 == ST2
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "KO not strictly decreasing" in str(exc_info.value)


def test_missing_ko_value_raises():
    sp = make_sp()
    sp["die_ko_3_mm"] = None
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "missing" in str(exc_info.value).lower()


# ── validate_setpoints: feed/stopper invariant ────────────────────────────────

def test_feed_equal_to_stopper_raises():
    sp = make_sp(feed_mm=55.8, stopper_mm=55.8)
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "short-feed" in str(exc_info.value)


def test_feed_less_than_stopper_raises():
    sp = make_sp(feed_mm=50.0, stopper_mm=55.8)
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "short-feed" in str(exc_info.value)


def test_missing_feed_raises():
    sp = make_sp()
    del sp["feed_mm"]
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "feed_mm" in str(exc_info.value)


def test_missing_stopper_raises():
    sp = make_sp()
    del sp["stopper_mm"]
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "stopper_mm" in str(exc_info.value)


# ── validate_setpoints: cutoff/OAL invariant ─────────────────────────────────

def test_cutoff_less_than_oal_raises():
    sp = make_sp(cutoff_in=1.900, oal_in=2.000)
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "cutoff" in str(exc_info.value)


def test_cutoff_equal_to_oal_raises():
    sp = make_sp(cutoff_in=2.000, oal_in=2.000)
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    assert "cutoff" in str(exc_info.value)


def test_missing_oal_skips_cutoff_check():
    sp = make_sp()
    del sp["oal_in"]
    validate_setpoints({"MM-TEST-WS": sp})  # no oal → skip cutoff check, no error


# ── validate_setpoints: multiple violations collected ────────────────────────

def test_multiple_violations_all_reported():
    sp = make_sp(
        die_ko_1_mm=50.0, die_ko_2_mm=80.0,  # KO wrong
        feed_mm=10.0, stopper_mm=55.8,        # short feed
        cutoff_in=1.0, oal_in=2.0,            # cutoff too short
    )
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-TEST-WS": sp})
    msg = str(exc_info.value)
    assert "KO" in msg
    assert "short-feed" in msg
    assert "cutoff" in msg


def test_errors_from_multiple_parts_all_reported():
    bad1 = make_sp(die_ko_1_mm=50.0, die_ko_2_mm=80.0)
    bad2 = make_sp(feed_mm=10.0, stopper_mm=55.8)
    with pytest.raises(SetpointDataError) as exc_info:
        validate_setpoints({"MM-PART-A": bad1, "MM-PART-B": bad2})
    msg = str(exc_info.value)
    assert "MM-PART-A" in msg
    assert "MM-PART-B" in msg


# ── validate_setpoints: against live SETPOINTS ───────────────────────────────

def test_production_setpoints_are_valid():
    """The real SETPOINTS dict must pass all invariants — this is the key safety gate."""
    from data import SETPOINTS
    validate_setpoints(SETPOINTS)


# ── check_short_feed ─────────────────────────────────────────────────────────

def test_check_short_feed_safe():
    sp = make_sp(feed_mm=59.8, stopper_mm=55.8)
    assert check_short_feed(sp) is False


def test_check_short_feed_equal_warns():
    sp = make_sp(feed_mm=55.8, stopper_mm=55.8)
    assert check_short_feed(sp) is True


def test_check_short_feed_less_warns():
    sp = make_sp(feed_mm=50.0, stopper_mm=55.8)
    assert check_short_feed(sp) is True


def test_check_short_feed_missing_feed_warns():
    sp = make_sp()
    del sp["feed_mm"]
    assert check_short_feed(sp) is True


def test_check_short_feed_missing_stopper_warns():
    sp = make_sp()
    del sp["stopper_mm"]
    assert check_short_feed(sp) is True


def test_check_short_feed_both_missing_warns():
    assert check_short_feed({}) is True
