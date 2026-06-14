# SetPoint Build Plan

**Project:** SetPoint — Intelligent Setup Agent for Cold Heading Operations
**Machine:** MM-14 (Jern Yao JBF-30B4SUL), Mimir Metals

---

## Steps

### Step 1: Data Layer — `data.py` ✅ COMPLETE
- `SETPOINTS` — all part setpoints for 6 wire families (250, 312, 375, 500, 562, 625)
- `TOOLING` — 4-station tooling lists per family
- `FAMILY_MAP` — blueprint/progression Drive file IDs per family
- `ALL_PART_NUMBERS` — naturally sorted list (digit-aware, so 1000 sorts after 250)
- Helpers: `get_family_key()`, `get_dia_code()`

### Step 2: Validation + Tests — `validation.py`, `tests/test_validation.py` ✅ COMPLETE
- `SetpointDataError` exception class
- `validate_setpoints()` — startup invariant checker: KO strictly decreasing ST1→ST4, feed > stopper, cutoff > OAL
- `check_short_feed()` — runtime guardrail, fails closed (missing data = warn, never report safe)
- 21 test cases covering all invariants, multi-part error collection, and live SETPOINTS

### Step 3: UI + Parsing Tests + Requirements ✅ COMPLETE (session 2026-05-31)

#### `requirements.txt`
```
streamlit>=1.35.0
google-genai>=0.3.0
google-auth>=2.29.0
google-api-python-client>=2.130.0
pdf2image>=1.17.0
Pillow>=10.0.0
```

#### `tests/test_parsing.py`
Six offline tests (no API key, no mocks):
1. Exact part number → `confidence="high"` (offline exact-match fallback)
2. Lowercase exact match → normalized to uppercase, high confidence
3. Unknown string → `confidence="none"`, `part_number=None`
4. `_enforce_known_part` with off-list part number → forces `none`, clears part
5. `_enforce_known_part` with valid part + invalid confidence string → normalizes to `"low"`
6. `_enforce_known_part` with valid part + valid confidence → passes through unchanged

#### `app.py` — Page flow

**Startup (before any UI):**
- `validate_setpoints(SETPOINTS)` — `st.error` + `st.stop()` if it raises

**Session state:**
- `loaded_part` — currently active part number (None until loaded)
- `pending_result` — parse result awaiting operator confirmation (None if none pending)

**Input section (two columns):**
- Left: text input + "Look Up" button → calls `parse_part_number()`
- Right: Browse selectbox over `ALL_PART_NUMBERS`, `on_change` callback loads directly

**Confidence gate (Look Up path only):**
- `"high"` → set `loaded_part`, `st.rerun()`
- `"medium"` or `"low"` → yellow warning showing matched part + "Confirm — Load [part]" button
- `"none"` / `part_number=None` → red error, no auto-load

**Setup packet — four tabs:**

| Tab | Content |
|---|---|
| Setpoints | Metrics row (stopper, feed, feed roll PSI, finger clamp PSI); station table ST1–ST4 columns (die KO, wedge, punch-die gap); finger CAM table; notes via `st.info` |
| Tooling | Station table ST1–ST4 (description, die, punch, punch pin, spacer, KO pin); fingers metrics; tooling notes |
| Blueprint | `render_drive_pdf(blueprint_drive_id, caption)` |
| Progression | `render_drive_pdf(progression_drive_id, caption)` |

**Safety:**
- `check_short_feed(sp)` banner shown if True, before tabs render
- No `unsafe_allow_html=True` used anywhere — all content through safe Streamlit widgets

---

## Pre-existing modules (not rebuilt in Steps 1–3)
- `parsing.py` — Gemini part-number resolution with exact-match offline fallback
- `drive.py` — Drive download + PDF render + `render_drive_pdf` UI helper

---

## Definition of done
- [x] `tests/test_validation.py` passes
- [x] `tests/test_parsing.py` passes
- [x] App boots and runs `validate_setpoints` clean
- [x] Low-confidence input asks for confirmation before loading
- [x] Blueprint + progression both use `render_drive_pdf` with identical fallback behavior

---

## Next session — Step 4 (future)
- Wire in real Google Drive file IDs in `FAMILY_MAP` (blueprint and progression per family)
- End-to-end test: part loads, blueprint renders from Drive
- Cloud Run Dockerfile + deployment
