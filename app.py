"""
SetPoint — Streamlit UI
Mimir Logic LLC
Page flow and display only. No business logic, no Drive calls, no model calls.
"""

from __future__ import annotations

from dotenv import load_dotenv
load_dotenv()

import logging

import streamlit as st

from data import (
    ALL_PART_NUMBERS,
    FAMILY_MAP,
    SETPOINTS,
    TOOLING,
    get_dia_code,
    get_family_key,
)
from drive import render_drive_pdf
from parsing import parse_part_number
from validation import SetpointDataError, check_short_feed, validate_setpoints

logging.basicConfig(level=logging.INFO)

st.set_page_config(
    page_title="SetPoint — MM-14",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Startup validation ────────────────────────────────────────────────────────
try:
    validate_setpoints(SETPOINTS)
except SetpointDataError as exc:
    st.error(
        "**Setpoint data error — app cannot start until the data is fixed.**\n\n"
        f"```\n{exc}\n```"
    )
    st.stop()

# ── Session state ─────────────────────────────────────────────────────────────
for _k, _v in [("loaded_part", None), ("pending_result", None)]:
    if _k not in st.session_state:
        st.session_state[_k] = _v


def _on_browse_change() -> None:
    val = st.session_state.browse_select
    if val != "— select —":
        st.session_state.loaded_part = val
        st.session_state.pending_result = None


# ── Header ────────────────────────────────────────────────────────────────────
st.title("SetPoint")
st.caption("MM-14 · Jern Yao JBF-30B4SUL · Mimir Metals")
st.divider()

# ── Input ─────────────────────────────────────────────────────────────────────
col_text, col_browse = st.columns([3, 2])

with col_text:
    user_text = st.text_input(
        "Part number or description",
        placeholder='"3/8 x 2"  or  "MM-375-200-WS"',
        key="text_input",
    )
    lookup_clicked = st.button("Look Up", type="primary", use_container_width=True)

with col_browse:
    st.markdown("**Browse**")
    st.selectbox(
        "Part number",
        options=["— select —"] + ALL_PART_NUMBERS,
        label_visibility="collapsed",
        key="browse_select",
        on_change=_on_browse_change,
    )

# ── Look Up handler ───────────────────────────────────────────────────────────
if lookup_clicked and user_text.strip():
    with st.spinner("Looking up part…"):
        result = parse_part_number(user_text.strip())
    if result["confidence"] == "high":
        st.session_state.loaded_part = result["part_number"]
        st.session_state.pending_result = None
        st.rerun()
    else:
        st.session_state.pending_result = result

# ── Confirmation / error gate ─────────────────────────────────────────────────
if st.session_state.pending_result:
    r = st.session_state.pending_result
    pn_pending = r.get("part_number")
    msg = r.get("message", "") or ""
    if pn_pending:
        sp_desc = SETPOINTS[pn_pending]["description"]
        st.warning(
            f"Matched **{pn_pending}** — {sp_desc}  \n"
            f"Confidence: **{r['confidence']}**"
            + (f"  \n{msg}" if msg else ""),
        )
        if st.button(f"Confirm — Load {pn_pending}", type="primary"):
            st.session_state.loaded_part = pn_pending
            st.session_state.pending_result = None
            st.rerun()
    else:
        st.error(
            msg or "Could not identify a part number. Try the exact part number or use Browse."
        )

# ── Require a loaded part to continue ────────────────────────────────────────
pn = st.session_state.loaded_part
if not pn:
    st.stop()

sp = SETPOINTS[pn]
family_key = get_family_key(pn)
dia_code = get_dia_code(pn)
family = FAMILY_MAP.get(dia_code, {})

# ── Part header ───────────────────────────────────────────────────────────────
st.subheader(sp["description"])
h1, h2, h3, h4 = st.columns(4)
h1.metric("OAL", f"{sp['oal_in']:.3f} in")
h2.metric("Wire Dia", f"{sp['wire_dia_mm']} mm")
h3.metric("Cutoff", f"{sp['cutoff_in']:.3f} in")
h4.metric("Part Number", pn)

if check_short_feed(sp):
    st.warning(
        "SHORT-FEED WARNING — feed_mm is at or below stopper_mm. "
        "Verify feed and stopper settings before running.",
        icon="⚠️",
    )

st.divider()

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab_sp, tab_tooling, tab_bp, tab_prog = st.tabs(
    ["Setpoints", "Tooling", "Blueprint", "Progression"]
)

# ── Setpoints tab ─────────────────────────────────────────────────────────────
with tab_sp:
    st.markdown("**Wire Feed & Pressure**")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Stopper", f"{sp['stopper_mm']} mm")
    m2.metric("Feed", f"{sp['feed_mm']} mm")
    m3.metric("Feed Roll", f"{sp['feed_roll_psi']} PSI")
    m4.metric("Finger Clamp", f"{sp['finger_clamp_psi']} PSI")

    st.markdown("**Station Setpoints**")
    st.dataframe(
        {
            "Setpoint": ["Die KO (mm)", "Wedge (mm)", "Punch-Die Gap (mm)"],
            "ST1": [sp["die_ko_1_mm"], sp["wedge_1_mm"], sp["punch_die_gap_1"]],
            "ST2": [sp["die_ko_2_mm"], sp["wedge_2_mm"], sp["punch_die_gap_2"]],
            "ST3": [sp["die_ko_3_mm"], sp["wedge_3_mm"], sp["punch_die_gap_3"]],
            "ST4": [sp["die_ko_4_mm"], sp["wedge_4_mm"], sp["punch_die_gap_4"]],
        },
        hide_index=True,
        use_container_width=True,
    )

    st.markdown("**Finger CAM Settings**")
    st.dataframe(
        {
            "Finger": ["Finger 1", "Finger 2"],
            "CAM1": [sp["finger_1_cam1"], sp["finger_2_cam1"]],
            "CAM2": [sp["finger_1_cam2"], sp["finger_2_cam2"]],
        },
        hide_index=True,
        use_container_width=False,
    )

    notes = sp.get("notes", "")
    if notes:
        st.info(notes)

# ── Tooling tab ───────────────────────────────────────────────────────────────
with tab_tooling:
    tooling = TOOLING.get(family_key)
    if not tooling:
        st.info(f"No tooling data found for family {family_key}.")
    else:
        st.dataframe(
            {
                "Component": ["Description", "Die", "Punch", "Punch Pin", "Spacer", "KO Pin"],
                "ST1": [
                    tooling["station_1"]["description"],
                    tooling["station_1"]["die"],
                    tooling["station_1"]["punch"],
                    tooling["station_1"]["punch_pin"],
                    tooling["station_1"]["spacer"],
                    tooling["station_1"]["ko_pin"],
                ],
                "ST2": [
                    tooling["station_2"]["description"],
                    tooling["station_2"]["die"],
                    tooling["station_2"]["punch"],
                    tooling["station_2"]["punch_pin"],
                    tooling["station_2"]["spacer"],
                    tooling["station_2"]["ko_pin"],
                ],
                "ST3": [
                    tooling["station_3"]["description"],
                    tooling["station_3"]["die"],
                    tooling["station_3"]["punch"],
                    tooling["station_3"]["punch_pin"],
                    tooling["station_3"]["spacer"],
                    tooling["station_3"]["ko_pin"],
                ],
                "ST4": [
                    tooling["station_4"]["description"],
                    tooling["station_4"]["die"],
                    tooling["station_4"]["punch"],
                    tooling["station_4"]["punch_pin"],
                    tooling["station_4"]["spacer"],
                    tooling["station_4"]["ko_pin"],
                ],
            },
            hide_index=True,
            use_container_width=True,
        )

        fingers = tooling.get("fingers", {})
        if fingers:
            st.markdown("**Fingers**")
            f_cols = st.columns(len(fingers))
            for i, (fname, fid) in enumerate(fingers.items()):
                f_cols[i].metric(fname.replace("_", " ").title(), fid)

        tooling_notes = tooling.get("notes", "")
        if tooling_notes:
            st.info(tooling_notes)

# ── Blueprint tab ─────────────────────────────────────────────────────────────
with tab_bp:
    render_drive_pdf(
        family.get("blueprint_drive_id", ""),
        caption=f"Blueprint — {family.get('label', family_key)}",
    )

# ── Progression tab ───────────────────────────────────────────────────────────
with tab_prog:
    render_drive_pdf(
        family.get("progression_drive_id", ""),
        caption=f"Progression — {family.get('label', family_key)}",
    )
