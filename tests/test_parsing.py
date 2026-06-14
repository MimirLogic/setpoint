"""
Tests for parsing.py — offline only, no API key, no mocks required.
Covers the exact-match fallback and the _enforce_known_part defense layer.
"""

from parsing import _enforce_known_part, parse_part_number


# ── Exact-match fallback (no API key) ────────────────────────────────────────

def test_exact_match_known_part_returns_high():
    result = parse_part_number("MM-375-200-WS")
    assert result["confidence"] == "high"
    assert result["part_number"] == "MM-375-200-WS"
    assert result["message"] == ""


def test_exact_match_case_insensitive():
    result = parse_part_number("mm-375-200-ws")
    assert result["confidence"] == "high"
    assert result["part_number"] == "MM-375-200-WS"


def test_unknown_input_returns_none_confidence():
    result = parse_part_number("something completely unknown xyz")
    assert result["confidence"] == "none"
    assert result["part_number"] is None


# ── _enforce_known_part defense layer ────────────────────────────────────────

def test_enforce_strips_hallucinated_part():
    raw = {"part_number": "MM-999-999-WS", "confidence": "high", "message": ""}
    out = _enforce_known_part(raw)
    assert out["part_number"] is None
    assert out["confidence"] == "none"


def test_enforce_normalizes_invalid_confidence():
    raw = {"part_number": "MM-375-200-WS", "confidence": "very_high", "message": ""}
    out = _enforce_known_part(raw)
    assert out["part_number"] == "MM-375-200-WS"
    assert out["confidence"] == "low"


def test_enforce_passes_through_valid_result():
    raw = {"part_number": "MM-500-300-WS", "confidence": "medium", "message": "matched by length"}
    out = _enforce_known_part(raw)
    assert out["part_number"] == "MM-500-300-WS"
    assert out["confidence"] == "medium"
    assert out["message"] == "matched by length"
