"""
SetPoint — Data Module
Mimir Logic LLC
All setpoints and tooling data for Mimir Metals MM-14
"""

import re

# ── FAMILY MAP ────────────────────────────────────────────────────────
# Maps wire diameter code → blueprint PDF name, progression PDF name, Drive file IDs
# Update DRIVE_IDS with actual Google Drive file IDs after connecting Drive

FAMILY_MAP = {
    "250": {
        "label": '1/4" Weld Stud',
        "blueprint_pdf": "MM-250-WS-FAMILY.pdf",
        "progression_pdf": "MM-250-WS-PROGRESSION.pdf",
        "blueprint_drive_id": "",   # ← paste Drive file ID here
        "progression_drive_id": "", # ← paste Drive file ID here
    },
    "312": {
        "label": '5/16" Weld Stud',
        "blueprint_pdf": "MM-312-WS-FAMILY.pdf",
        "progression_pdf": "MM-312-WS-PROGRESSION.pdf",
        "blueprint_drive_id": "",
        "progression_drive_id": "",
    },
    "375": {
        "label": '3/8" Weld Stud',
        "blueprint_pdf": "MM-375-WS-FAMILY.pdf",
        "progression_pdf": "MM-375-WS-PROGRESSION.pdf",
        "blueprint_drive_id": "",
        "progression_drive_id": "",
    },
    "500": {
        "label": '1/2" Weld Stud',
        "blueprint_pdf": "MM-500-WS-FAMILY.pdf",
        "progression_pdf": "MM-500-WS-PROGRESSION.pdf",
        "blueprint_drive_id": "",
        "progression_drive_id": "",
    },
    "562": {
        "label": '9/16" Weld Stud',
        "blueprint_pdf": "MM-562-WS-FAMILY.pdf",
        "progression_pdf": "MM-562-WS-PROGRESSION.pdf",
        "blueprint_drive_id": "",
        "progression_drive_id": "",
    },
    "625": {
        "label": '5/8" Weld Stud',
        "blueprint_pdf": "MM-625-WS-FAMILY.pdf",
        "progression_pdf": "MM-625-WS-PROGRESSION.pdf",
        "blueprint_drive_id": "",
        "progression_drive_id": "",
    },
}

# ── TOOLING LISTS ─────────────────────────────────────────────────────
TOOLING = {
    "MM-250-WS": {
        "family": '1/4" Weld Stud', "wire_dia_in": 0.250, "machine": "MM-14",
        "station_1": {"description": "Upset / Point Initiation", "die": "MM-250-D1", "punch": "MM-250-P1", "punch_pin": "MM-250-PP1", "spacer": "MM-250-SP1", "ko_pin": "MM-250-KO1"},
        "station_2": {"description": "Cone / Point Forming",     "die": "MM-250-D2", "punch": "MM-250-P2", "punch_pin": "MM-250-PP2", "spacer": "MM-250-SP2", "ko_pin": "MM-250-KO2"},
        "station_3": {"description": "Head Form / Point Finish", "die": "MM-250-D3", "punch": "MM-250-P3", "punch_pin": "MM-250-PP3", "spacer": "MM-250-SP3", "ko_pin": "MM-250-KO3"},
        "station_4": {"description": "Final Head Coin / Size",   "die": "MM-250-D4", "punch": "MM-250-P4", "punch_pin": "MM-250-PP4", "spacer": "MM-250-SP4", "ko_pin": "MM-250-KO4"},
        "fingers": {"finger_1": "MM-250-F1", "finger_2": "MM-250-F2"},
        "notes": "Fingers sensitive on this family — check clamp pressure before run. ST1 punch pin sets point depth, do not substitute with larger family.",
    },
    "MM-312-WS": {
        "family": '5/16" Weld Stud', "wire_dia_in": 0.312, "machine": "MM-14",
        "station_1": {"description": "Upset / Point Initiation", "die": "MM-312-D1", "punch": "MM-312-P1", "punch_pin": "MM-312-PP1", "spacer": "MM-312-SP1", "ko_pin": "MM-312-KO1"},
        "station_2": {"description": "Cone / Point Forming",     "die": "MM-312-D2", "punch": "MM-312-P2", "punch_pin": "MM-312-PP2", "spacer": "MM-312-SP2", "ko_pin": "MM-312-KO2"},
        "station_3": {"description": "Head Form / Point Finish", "die": "MM-312-D3", "punch": "MM-312-P3", "punch_pin": "MM-312-PP3", "spacer": "MM-312-SP3", "ko_pin": "MM-312-KO3"},
        "station_4": {"description": "Final Head Coin / Size",   "die": "MM-312-D4", "punch": "MM-312-P4", "punch_pin": "MM-312-PP4", "spacer": "MM-312-SP4", "ko_pin": "MM-312-KO4"},
        "fingers": {"finger_1": "MM-312-F1", "finger_2": "MM-312-F2"},
        "notes": "ST2 die — confirm MM-312-D2 is loaded, not MM-250-D2.",
    },
    "MM-375-WS": {
        "family": '3/8" Weld Stud', "wire_dia_in": 0.375, "machine": "MM-14",
        "station_1": {"description": "Upset / Point Initiation", "die": "MM-375-D1", "punch": "MM-375-P1", "punch_pin": "MM-375-PP1", "spacer": "MM-375-SP1", "ko_pin": "MM-375-KO1"},
        "station_2": {"description": "Cone / Point Forming",     "die": "MM-375-D2", "punch": "MM-375-P2", "punch_pin": "MM-375-PP2", "spacer": "MM-375-SP2", "ko_pin": "MM-375-KO2"},
        "station_3": {"description": "Head Form / Point Finish", "die": "MM-375-D3", "punch": "MM-375-P3", "punch_pin": "MM-375-PP3", "spacer": "MM-375-SP3", "ko_pin": "MM-375-KO3"},
        "station_4": {"description": "Final Head Coin / Size",   "die": "MM-375-D4", "punch": "MM-375-P4", "punch_pin": "MM-375-PP4", "spacer": "MM-375-SP4", "ko_pin": "MM-375-KO4"},
        "fingers": {"finger_1": "MM-375-F1", "finger_2": "MM-375-F2"},
        "notes": "Highest volume family — check die wear every 50K pieces. KO pins at ST3/ST4 wear faster on this size.",
    },
    "MM-500-WS": {
        "family": '1/2" Weld Stud', "wire_dia_in": 0.500, "machine": "MM-14",
        "station_1": {"description": "Upset / Point Initiation", "die": "MM-500-D1", "punch": "MM-500-P1", "punch_pin": "MM-500-PP1", "spacer": "MM-500-SP1", "ko_pin": "MM-500-KO1"},
        "station_2": {"description": "Cone / Point Forming",     "die": "MM-500-D2", "punch": "MM-500-P2", "punch_pin": "MM-500-PP2", "spacer": "MM-500-SP2", "ko_pin": "MM-500-KO2"},
        "station_3": {"description": "Head Form / Point Finish", "die": "MM-500-D3", "punch": "MM-500-P3", "punch_pin": "MM-500-PP3", "spacer": "MM-500-SP3", "ko_pin": "MM-500-KO3"},
        "station_4": {"description": "Final Head Coin / Size",   "die": "MM-500-D4", "punch": "MM-500-P4", "punch_pin": "MM-500-PP4", "spacer": "MM-500-SP4", "ko_pin": "MM-500-KO4"},
        "fingers": {"finger_1": "MM-500-F1", "finger_2": "MM-500-F2"},
        "notes": "Higher feed roll pressure required. Verify finger timing CAM settings before first cycle — heavier wire can cause transfer misses at ST2.",
    },
    "MM-562-WS": {
        "family": '9/16" Weld Stud', "wire_dia_in": 0.562, "machine": "MM-14",
        "station_1": {"description": "Upset / Point Initiation", "die": "MM-562-D1", "punch": "MM-562-P1", "punch_pin": "MM-562-PP1", "spacer": "MM-562-SP1", "ko_pin": "MM-562-KO1"},
        "station_2": {"description": "Cone / Point Forming",     "die": "MM-562-D2", "punch": "MM-562-P2", "punch_pin": "MM-562-PP2", "spacer": "MM-562-SP2", "ko_pin": "MM-562-KO2"},
        "station_3": {"description": "Head Form / Point Finish", "die": "MM-562-D3", "punch": "MM-562-P3", "punch_pin": "MM-562-PP3", "spacer": "MM-562-SP3", "ko_pin": "MM-562-KO3"},
        "station_4": {"description": "Final Head Coin / Size",   "die": "MM-562-D4", "punch": "MM-562-P4", "punch_pin": "MM-562-PP4", "spacer": "MM-562-SP4", "ko_pin": "MM-562-KO4"},
        "fingers": {"finger_1": "MM-562-F1", "finger_2": "MM-562-F2"},
        "notes": "9/16\" and 5/8\" share the same finger pair design — NOT interchangeable with smaller families. Punch pins PP3/PP4 are longest in shop — store vertically.",
    },
    "MM-625-WS": {
        "family": '5/8" Weld Stud', "wire_dia_in": 0.625, "machine": "MM-14",
        "station_1": {"description": "Upset / Point Initiation", "die": "MM-625-D1", "punch": "MM-625-P1", "punch_pin": "MM-625-PP1", "spacer": "MM-625-SP1", "ko_pin": "MM-625-KO1"},
        "station_2": {"description": "Cone / Point Forming",     "die": "MM-625-D2", "punch": "MM-625-P2", "punch_pin": "MM-625-PP2", "spacer": "MM-625-SP2", "ko_pin": "MM-625-KO2"},
        "station_3": {"description": "Head Form / Point Finish", "die": "MM-625-D3", "punch": "MM-625-P3", "punch_pin": "MM-625-PP3", "spacer": "MM-625-SP3", "ko_pin": "MM-625-KO3"},
        "station_4": {"description": "Final Head Coin / Size",   "die": "MM-625-D4", "punch": "MM-625-P4", "punch_pin": "MM-625-PP4", "spacer": "MM-625-SP4", "ko_pin": "MM-625-KO4"},
        "fingers": {"finger_1": "MM-625-F1", "finger_2": "MM-625-F2"},
        "notes": "Heaviest wire on MM-14 — run at 80% speed until confirmed good on first 25 pieces. ST4 die wears fastest — inspect every 40K pieces.",
    },
}

# ── SETPOINTS ─────────────────────────────────────────────────────────
SETPOINTS = {
    # ═══════════════════════════════════════════
    # 1/4" FAMILY  wire 0.250" / 6.35mm
    # ═══════════════════════════════════════════
    "MM-250-075-WS": {
        "description": '1/4" x 0.750" Weld Stud', "family": "MM-250-WS", "oal_in": 0.750, "wire_dia_mm": 6.35, "cutoff_in": 0.820,
        "die_ko_1_mm": 42.5, "die_ko_2_mm": 37.8, "die_ko_3_mm": 28.4, "die_ko_4_mm": 19.1,
        "wedge_1_mm": 38.0, "wedge_2_mm": 43.5, "wedge_3_mm": 44.0, "wedge_4_mm": 32.0,
        "stopper_mm": 19.8, "feed_mm": 21.5, "feed_roll_psi": 35.0, "finger_clamp_psi": 28.0,
        "finger_1_cam1": 42.0, "finger_1_cam2": 38.0, "finger_2_cam1": 44.0, "finger_2_cam2": 40.0,
        "punch_die_gap_1": 1.5, "punch_die_gap_2": 1.2, "punch_die_gap_3": 1.0, "punch_die_gap_4": 0.8,
        "notes": "Shortest part in shop. Run at 65% speed until first 10 confirmed good.",
    },
    "MM-250-100-WS": {
        "description": '1/4" x 1.000" Weld Stud', "family": "MM-250-WS", "oal_in": 1.000, "wire_dia_mm": 6.35, "cutoff_in": 1.085,
        "die_ko_1_mm": 54.2, "die_ko_2_mm": 48.6, "die_ko_3_mm": 36.8, "die_ko_4_mm": 25.4,
        "wedge_1_mm": 38.5, "wedge_2_mm": 44.0, "wedge_3_mm": 44.5, "wedge_4_mm": 32.5,
        "stopper_mm": 26.2, "feed_mm": 28.4, "feed_roll_psi": 35.0, "finger_clamp_psi": 28.0,
        "finger_1_cam1": 42.0, "finger_1_cam2": 38.0, "finger_2_cam1": 44.0, "finger_2_cam2": 40.0,
        "punch_die_gap_1": 1.5, "punch_die_gap_2": 1.2, "punch_die_gap_3": 1.0, "punch_die_gap_4": 0.8,
        "notes": "Standard baseline for 1/4\" family.",
    },
    "MM-250-150-WS": {
        "description": '1/4" x 1.500" Weld Stud', "family": "MM-250-WS", "oal_in": 1.500, "wire_dia_mm": 6.35, "cutoff_in": 1.600,
        "die_ko_1_mm": 78.5, "die_ko_2_mm": 71.2, "die_ko_3_mm": 54.6, "die_ko_4_mm": 38.1,
        "wedge_1_mm": 39.0, "wedge_2_mm": 44.5, "wedge_3_mm": 45.0, "wedge_4_mm": 33.0,
        "stopper_mm": 39.4, "feed_mm": 42.2, "feed_roll_psi": 35.0, "finger_clamp_psi": 28.0,
        "finger_1_cam1": 42.0, "finger_1_cam2": 38.0, "finger_2_cam1": 44.0, "finger_2_cam2": 40.0,
        "punch_die_gap_1": 1.5, "punch_die_gap_2": 1.2, "punch_die_gap_3": 1.0, "punch_die_gap_4": 0.8,
        "notes": "High runner. Check die wear every 75K pieces on this part.",
    },
    "MM-250-200-WS": {
        "description": '1/4" x 2.000" Weld Stud', "family": "MM-250-WS", "oal_in": 2.000, "wire_dia_mm": 6.35, "cutoff_in": 2.105,
        "die_ko_1_mm": 103.4, "die_ko_2_mm": 94.5, "die_ko_3_mm": 72.8, "die_ko_4_mm": 50.8,
        "wedge_1_mm": 39.5, "wedge_2_mm": 45.0, "wedge_3_mm": 45.5, "wedge_4_mm": 33.5,
        "stopper_mm": 52.6, "feed_mm": 56.0, "feed_roll_psi": 36.0, "finger_clamp_psi": 29.0,
        "finger_1_cam1": 43.0, "finger_1_cam2": 39.0, "finger_2_cam1": 45.0, "finger_2_cam2": 41.0,
        "punch_die_gap_1": 1.5, "punch_die_gap_2": 1.2, "punch_die_gap_3": 1.0, "punch_die_gap_4": 0.8,
        "notes": "",
    },
    "MM-250-250-WS": {
        "description": '1/4" x 2.500" Weld Stud', "family": "MM-250-WS", "oal_in": 2.500, "wire_dia_mm": 6.35, "cutoff_in": 2.615,
        "die_ko_1_mm": 128.2, "die_ko_2_mm": 117.4, "die_ko_3_mm": 90.6, "die_ko_4_mm": 63.5,
        "wedge_1_mm": 40.0, "wedge_2_mm": 45.5, "wedge_3_mm": 46.0, "wedge_4_mm": 34.0,
        "stopper_mm": 65.8, "feed_mm": 69.8, "feed_roll_psi": 36.0, "finger_clamp_psi": 29.0,
        "finger_1_cam1": 43.0, "finger_1_cam2": 39.0, "finger_2_cam1": 45.0, "finger_2_cam2": 41.0,
        "punch_die_gap_1": 1.5, "punch_die_gap_2": 1.2, "punch_die_gap_3": 1.0, "punch_die_gap_4": 0.8,
        "notes": "",
    },
    "MM-250-300-WS": {
        "description": '1/4" x 3.000" Weld Stud', "family": "MM-250-WS", "oal_in": 3.000, "wire_dia_mm": 6.35, "cutoff_in": 3.125,
        "die_ko_1_mm": 153.0, "die_ko_2_mm": 140.2, "die_ko_3_mm": 108.4, "die_ko_4_mm": 76.2,
        "wedge_1_mm": 40.5, "wedge_2_mm": 46.0, "wedge_3_mm": 46.5, "wedge_4_mm": 34.5,
        "stopper_mm": 79.0, "feed_mm": 83.6, "feed_roll_psi": 37.0, "finger_clamp_psi": 30.0,
        "finger_1_cam1": 43.0, "finger_1_cam2": 39.0, "finger_2_cam1": 45.0, "finger_2_cam2": 41.0,
        "punch_die_gap_1": 1.5, "punch_die_gap_2": 1.2, "punch_die_gap_3": 1.0, "punch_die_gap_4": 0.8,
        "notes": "Longest 1/4\" stud. Verify finger timing before run — transfer miss risk increases with length.",
    },
    # ═══════════════════════════════════════════
    # 5/16" FAMILY  wire 0.312" / 7.92mm
    # ═══════════════════════════════════════════
    "MM-312-075-WS": {
        "description": '5/16" x 0.750" Weld Stud', "family": "MM-312-WS", "oal_in": 0.750, "wire_dia_mm": 7.92, "cutoff_in": 0.835,
        "die_ko_1_mm": 46.0, "die_ko_2_mm": 41.2, "die_ko_3_mm": 31.5, "die_ko_4_mm": 19.1,
        "wedge_1_mm": 44.0, "wedge_2_mm": 50.5, "wedge_3_mm": 51.0, "wedge_4_mm": 38.0,
        "stopper_mm": 20.6, "feed_mm": 22.8, "feed_roll_psi": 38.0, "finger_clamp_psi": 31.0,
        "finger_1_cam1": 44.0, "finger_1_cam2": 40.0, "finger_2_cam1": 46.0, "finger_2_cam2": 42.0,
        "punch_die_gap_1": 1.8, "punch_die_gap_2": 1.5, "punch_die_gap_3": 1.2, "punch_die_gap_4": 1.0,
        "notes": "Confirm MM-312-D2 loaded — not MM-250-D2.",
    },
    "MM-312-100-WS": {
        "description": '5/16" x 1.000" Weld Stud', "family": "MM-312-WS", "oal_in": 1.000, "wire_dia_mm": 7.92, "cutoff_in": 1.095,
        "die_ko_1_mm": 58.5, "die_ko_2_mm": 52.4, "die_ko_3_mm": 40.2, "die_ko_4_mm": 25.4,
        "wedge_1_mm": 44.5, "wedge_2_mm": 51.0, "wedge_3_mm": 51.5, "wedge_4_mm": 38.5,
        "stopper_mm": 27.0, "feed_mm": 29.5, "feed_roll_psi": 38.0, "finger_clamp_psi": 31.0,
        "finger_1_cam1": 44.0, "finger_1_cam2": 40.0, "finger_2_cam1": 46.0, "finger_2_cam2": 42.0,
        "punch_die_gap_1": 1.8, "punch_die_gap_2": 1.5, "punch_die_gap_3": 1.2, "punch_die_gap_4": 1.0,
        "notes": "",
    },
    "MM-312-150-WS": {
        "description": '5/16" x 1.500" Weld Stud', "family": "MM-312-WS", "oal_in": 1.500, "wire_dia_mm": 7.92, "cutoff_in": 1.610,
        "die_ko_1_mm": 83.4, "die_ko_2_mm": 75.0, "die_ko_3_mm": 58.2, "die_ko_4_mm": 38.1,
        "wedge_1_mm": 45.0, "wedge_2_mm": 51.5, "wedge_3_mm": 52.0, "wedge_4_mm": 39.0,
        "stopper_mm": 40.5, "feed_mm": 43.8, "feed_roll_psi": 39.0, "finger_clamp_psi": 32.0,
        "finger_1_cam1": 44.5, "finger_1_cam2": 40.5, "finger_2_cam1": 46.5, "finger_2_cam2": 42.5,
        "punch_die_gap_1": 1.8, "punch_die_gap_2": 1.5, "punch_die_gap_3": 1.2, "punch_die_gap_4": 1.0,
        "notes": "",
    },
    "MM-312-200-WS": {
        "description": '5/16" x 2.000" Weld Stud', "family": "MM-312-WS", "oal_in": 2.000, "wire_dia_mm": 7.92, "cutoff_in": 2.115,
        "die_ko_1_mm": 108.2, "die_ko_2_mm": 97.5, "die_ko_3_mm": 75.8, "die_ko_4_mm": 50.8,
        "wedge_1_mm": 45.5, "wedge_2_mm": 52.0, "wedge_3_mm": 52.5, "wedge_4_mm": 39.5,
        "stopper_mm": 54.0, "feed_mm": 57.8, "feed_roll_psi": 39.0, "finger_clamp_psi": 32.0,
        "finger_1_cam1": 44.5, "finger_1_cam2": 40.5, "finger_2_cam1": 46.5, "finger_2_cam2": 42.5,
        "punch_die_gap_1": 1.8, "punch_die_gap_2": 1.5, "punch_die_gap_3": 1.2, "punch_die_gap_4": 1.0,
        "notes": "",
    },
    "MM-312-250-WS": {
        "description": '5/16" x 2.500" Weld Stud', "family": "MM-312-WS", "oal_in": 2.500, "wire_dia_mm": 7.92, "cutoff_in": 2.625,
        "die_ko_1_mm": 133.0, "die_ko_2_mm": 120.0, "die_ko_3_mm": 93.4, "die_ko_4_mm": 63.5,
        "wedge_1_mm": 46.0, "wedge_2_mm": 52.5, "wedge_3_mm": 53.0, "wedge_4_mm": 40.0,
        "stopper_mm": 67.5, "feed_mm": 71.8, "feed_roll_psi": 40.0, "finger_clamp_psi": 33.0,
        "finger_1_cam1": 45.0, "finger_1_cam2": 41.0, "finger_2_cam1": 47.0, "finger_2_cam2": 43.0,
        "punch_die_gap_1": 1.8, "punch_die_gap_2": 1.5, "punch_die_gap_3": 1.2, "punch_die_gap_4": 1.0,
        "notes": "",
    },
    "MM-312-300-WS": {
        "description": '5/16" x 3.000" Weld Stud', "family": "MM-312-WS", "oal_in": 3.000, "wire_dia_mm": 7.92, "cutoff_in": 3.135,
        "die_ko_1_mm": 157.8, "die_ko_2_mm": 142.5, "die_ko_3_mm": 111.0, "die_ko_4_mm": 76.2,
        "wedge_1_mm": 46.5, "wedge_2_mm": 53.0, "wedge_3_mm": 53.5, "wedge_4_mm": 40.5,
        "stopper_mm": 81.0, "feed_mm": 86.0, "feed_roll_psi": 40.0, "finger_clamp_psi": 33.0,
        "finger_1_cam1": 45.0, "finger_1_cam2": 41.0, "finger_2_cam1": 47.0, "finger_2_cam2": 43.0,
        "punch_die_gap_1": 1.8, "punch_die_gap_2": 1.5, "punch_die_gap_3": 1.2, "punch_die_gap_4": 1.0,
        "notes": "Longest 5/16\". Monitor transfer timing closely.",
    },
    "MM-312-400-WS": {
        "description": '5/16" x 4.000" Weld Stud', "family": "MM-312-WS", "oal_in": 4.000, "wire_dia_mm": 7.92, "cutoff_in": 4.145,
        "die_ko_1_mm": 207.0, "die_ko_2_mm": 187.5, "die_ko_3_mm": 147.0, "die_ko_4_mm": 101.6,
        "wedge_1_mm": 47.0, "wedge_2_mm": 53.5, "wedge_3_mm": 54.0, "wedge_4_mm": 41.0,
        "stopper_mm": 107.0, "feed_mm": 112.8, "feed_roll_psi": 41.0, "finger_clamp_psi": 34.0,
        "finger_1_cam1": 45.5, "finger_1_cam2": 41.5, "finger_2_cam1": 47.5, "finger_2_cam2": 43.5,
        "punch_die_gap_1": 1.8, "punch_die_gap_2": 1.5, "punch_die_gap_3": 1.2, "punch_die_gap_4": 1.0,
        "notes": "Verify finger timing. Transfer miss risk at this length.",
    },
    # ═══════════════════════════════════════════
    # 3/8" FAMILY  wire 0.375" / 9.53mm  HIGH VOLUME
    # ═══════════════════════════════════════════
    "MM-375-100-WS": {
        "description": '3/8" x 1.000" Weld Stud', "family": "MM-375-WS", "oal_in": 1.000, "wire_dia_mm": 9.53, "cutoff_in": 1.110,
        "die_ko_1_mm": 62.0, "die_ko_2_mm": 55.8, "die_ko_3_mm": 43.2, "die_ko_4_mm": 25.4,
        "wedge_1_mm": 50.0, "wedge_2_mm": 58.0, "wedge_3_mm": 58.5, "wedge_4_mm": 44.0,
        "stopper_mm": 27.8, "feed_mm": 30.5, "feed_roll_psi": 43.0, "finger_clamp_psi": 35.0,
        "finger_1_cam1": 46.0, "finger_1_cam2": 42.0, "finger_2_cam1": 48.0, "finger_2_cam2": 44.0,
        "punch_die_gap_1": 2.0, "punch_die_gap_2": 1.8, "punch_die_gap_3": 1.5, "punch_die_gap_4": 1.2,
        "notes": "HIGH VOLUME part. Check die wear every 50K pieces.",
    },
    "MM-375-150-WS": {
        "description": '3/8" x 1.500" Weld Stud', "family": "MM-375-WS", "oal_in": 1.500, "wire_dia_mm": 9.53, "cutoff_in": 1.622,
        "die_ko_1_mm": 87.8, "die_ko_2_mm": 79.4, "die_ko_3_mm": 61.8, "die_ko_4_mm": 38.1,
        "wedge_1_mm": 50.5, "wedge_2_mm": 58.5, "wedge_3_mm": 59.0, "wedge_4_mm": 44.5,
        "stopper_mm": 41.8, "feed_mm": 45.2, "feed_roll_psi": 44.0, "finger_clamp_psi": 36.0,
        "finger_1_cam1": 46.0, "finger_1_cam2": 42.0, "finger_2_cam1": 48.0, "finger_2_cam2": 44.0,
        "punch_die_gap_1": 2.0, "punch_die_gap_2": 1.8, "punch_die_gap_3": 1.5, "punch_die_gap_4": 1.2,
        "notes": "HIGH VOLUME part.",
    },
    "MM-375-200-WS": {
        "description": '3/8" x 2.000" Weld Stud', "family": "MM-375-WS", "oal_in": 2.000, "wire_dia_mm": 9.53, "cutoff_in": 2.132,
        "die_ko_1_mm": 113.6, "die_ko_2_mm": 103.0, "die_ko_3_mm": 80.4, "die_ko_4_mm": 50.8,
        "wedge_1_mm": 51.0, "wedge_2_mm": 59.0, "wedge_3_mm": 59.5, "wedge_4_mm": 45.0,
        "stopper_mm": 55.8, "feed_mm": 59.8, "feed_roll_psi": 44.0, "finger_clamp_psi": 36.0,
        "finger_1_cam1": 46.5, "finger_1_cam2": 42.5, "finger_2_cam1": 48.5, "finger_2_cam2": 44.5,
        "punch_die_gap_1": 2.0, "punch_die_gap_2": 1.8, "punch_die_gap_3": 1.5, "punch_die_gap_4": 1.2,
        "notes": "",
    },
    "MM-375-250-WS": {
        "description": '3/8" x 2.500" Weld Stud', "family": "MM-375-WS", "oal_in": 2.500, "wire_dia_mm": 9.53, "cutoff_in": 2.642,
        "die_ko_1_mm": 139.4, "die_ko_2_mm": 126.6, "die_ko_3_mm": 99.0, "die_ko_4_mm": 63.5,
        "wedge_1_mm": 51.5, "wedge_2_mm": 59.5, "wedge_3_mm": 60.0, "wedge_4_mm": 45.5,
        "stopper_mm": 69.8, "feed_mm": 74.4, "feed_roll_psi": 45.0, "finger_clamp_psi": 37.0,
        "finger_1_cam1": 46.5, "finger_1_cam2": 42.5, "finger_2_cam1": 48.5, "finger_2_cam2": 44.5,
        "punch_die_gap_1": 2.0, "punch_die_gap_2": 1.8, "punch_die_gap_3": 1.5, "punch_die_gap_4": 1.2,
        "notes": "",
    },
    "MM-375-300-WS": {
        "description": '3/8" x 3.000" Weld Stud', "family": "MM-375-WS", "oal_in": 3.000, "wire_dia_mm": 9.53, "cutoff_in": 3.152,
        "die_ko_1_mm": 165.2, "die_ko_2_mm": 150.2, "die_ko_3_mm": 117.6, "die_ko_4_mm": 76.2,
        "wedge_1_mm": 52.0, "wedge_2_mm": 60.0, "wedge_3_mm": 60.5, "wedge_4_mm": 46.0,
        "stopper_mm": 83.8, "feed_mm": 89.0, "feed_roll_psi": 45.0, "finger_clamp_psi": 37.0,
        "finger_1_cam1": 47.0, "finger_1_cam2": 43.0, "finger_2_cam1": 49.0, "finger_2_cam2": 45.0,
        "punch_die_gap_1": 2.0, "punch_die_gap_2": 1.8, "punch_die_gap_3": 1.5, "punch_die_gap_4": 1.2,
        "notes": "",
    },
    "MM-375-400-WS": {
        "description": '3/8" x 4.000" Weld Stud', "family": "MM-375-WS", "oal_in": 4.000, "wire_dia_mm": 9.53, "cutoff_in": 4.162,
        "die_ko_1_mm": 216.8, "die_ko_2_mm": 197.8, "die_ko_3_mm": 155.4, "die_ko_4_mm": 101.6,
        "wedge_1_mm": 52.5, "wedge_2_mm": 60.5, "wedge_3_mm": 61.0, "wedge_4_mm": 46.5,
        "stopper_mm": 111.4, "feed_mm": 117.2, "feed_roll_psi": 46.0, "finger_clamp_psi": 38.0,
        "finger_1_cam1": 47.0, "finger_1_cam2": 43.0, "finger_2_cam1": 49.0, "finger_2_cam2": 45.0,
        "punch_die_gap_1": 2.0, "punch_die_gap_2": 1.8, "punch_die_gap_3": 1.5, "punch_die_gap_4": 1.2,
        "notes": "Verify finger timing before run. Transfer miss risk at this length.",
    },
    "MM-375-500-WS": {
        "description": '3/8" x 5.000" Weld Stud', "family": "MM-375-WS", "oal_in": 5.000, "wire_dia_mm": 9.53, "cutoff_in": 5.172,
        "die_ko_1_mm": 268.4, "die_ko_2_mm": 245.4, "die_ko_3_mm": 193.2, "die_ko_4_mm": 127.0,
        "wedge_1_mm": 53.0, "wedge_2_mm": 61.0, "wedge_3_mm": 61.5, "wedge_4_mm": 47.0,
        "stopper_mm": 139.0, "feed_mm": 145.4, "feed_roll_psi": 47.0, "finger_clamp_psi": 38.0,
        "finger_1_cam1": 47.5, "finger_1_cam2": 43.5, "finger_2_cam1": 49.5, "finger_2_cam2": 45.5,
        "punch_die_gap_1": 2.0, "punch_die_gap_2": 1.8, "punch_die_gap_3": 1.5, "punch_die_gap_4": 1.2,
        "notes": "Long stud — run at 75% speed until 10 confirmed good.",
    },
    "MM-375-600-WS": {
        "description": '3/8" x 6.000" Weld Stud', "family": "MM-375-WS", "oal_in": 6.000, "wire_dia_mm": 9.53, "cutoff_in": 6.182,
        "die_ko_1_mm": 320.0, "die_ko_2_mm": 293.0, "die_ko_3_mm": 231.0, "die_ko_4_mm": 152.4,
        "wedge_1_mm": 53.5, "wedge_2_mm": 61.5, "wedge_3_mm": 62.0, "wedge_4_mm": 47.5,
        "stopper_mm": 166.6, "feed_mm": 173.6, "feed_roll_psi": 48.0, "finger_clamp_psi": 39.0,
        "finger_1_cam1": 48.0, "finger_1_cam2": 44.0, "finger_2_cam1": 50.0, "finger_2_cam2": 46.0,
        "punch_die_gap_1": 2.0, "punch_die_gap_2": 1.8, "punch_die_gap_3": 1.5, "punch_die_gap_4": 1.2,
        "notes": "Longest 3/8\". Supervisor sign-off required before full production run.",
    },
    # ═══════════════════════════════════════════
    # 1/2" FAMILY  wire 0.500" / 12.70mm
    # ═══════════════════════════════════════════
    "MM-500-150-WS": {
        "description": '1/2" x 1.500" Weld Stud', "family": "MM-500-WS", "oal_in": 1.500, "wire_dia_mm": 12.70, "cutoff_in": 1.640,
        "die_ko_1_mm": 92.0, "die_ko_2_mm": 83.2, "die_ko_3_mm": 65.0, "die_ko_4_mm": 38.1,
        "wedge_1_mm": 56.0, "wedge_2_mm": 65.0, "wedge_3_mm": 65.5, "wedge_4_mm": 50.0,
        "stopper_mm": 42.5, "feed_mm": 46.2, "feed_roll_psi": 49.0, "finger_clamp_psi": 41.0,
        "finger_1_cam1": 48.0, "finger_1_cam2": 44.0, "finger_2_cam1": 50.0, "finger_2_cam2": 46.0,
        "punch_die_gap_1": 2.2, "punch_die_gap_2": 2.0, "punch_die_gap_3": 1.8, "punch_die_gap_4": 1.5,
        "notes": "Verify finger cam settings before first cycle.",
    },
    "MM-500-200-WS": {
        "description": '1/2" x 2.000" Weld Stud', "family": "MM-500-WS", "oal_in": 2.000, "wire_dia_mm": 12.70, "cutoff_in": 2.150,
        "die_ko_1_mm": 118.8, "die_ko_2_mm": 108.0, "die_ko_3_mm": 84.8, "die_ko_4_mm": 50.8,
        "wedge_1_mm": 56.5, "wedge_2_mm": 65.5, "wedge_3_mm": 66.0, "wedge_4_mm": 50.5,
        "stopper_mm": 56.0, "feed_mm": 60.4, "feed_roll_psi": 50.0, "finger_clamp_psi": 42.0,
        "finger_1_cam1": 48.0, "finger_1_cam2": 44.0, "finger_2_cam1": 50.0, "finger_2_cam2": 46.0,
        "punch_die_gap_1": 2.2, "punch_die_gap_2": 2.0, "punch_die_gap_3": 1.8, "punch_die_gap_4": 1.5,
        "notes": "Standard baseline for 1/2\" family.",
    },
    "MM-500-250-WS": {
        "description": '1/2" x 2.500" Weld Stud', "family": "MM-500-WS", "oal_in": 2.500, "wire_dia_mm": 12.70, "cutoff_in": 2.660,
        "die_ko_1_mm": 145.6, "die_ko_2_mm": 132.8, "die_ko_3_mm": 104.6, "die_ko_4_mm": 63.5,
        "wedge_1_mm": 57.0, "wedge_2_mm": 66.0, "wedge_3_mm": 66.5, "wedge_4_mm": 51.0,
        "stopper_mm": 69.5, "feed_mm": 74.6, "feed_roll_psi": 50.0, "finger_clamp_psi": 42.0,
        "finger_1_cam1": 48.5, "finger_1_cam2": 44.5, "finger_2_cam1": 50.5, "finger_2_cam2": 46.5,
        "punch_die_gap_1": 2.2, "punch_die_gap_2": 2.0, "punch_die_gap_3": 1.8, "punch_die_gap_4": 1.5,
        "notes": "",
    },
    "MM-500-300-WS": {
        "description": '1/2" x 3.000" Weld Stud', "family": "MM-500-WS", "oal_in": 3.000, "wire_dia_mm": 12.70, "cutoff_in": 3.170,
        "die_ko_1_mm": 172.4, "die_ko_2_mm": 157.6, "die_ko_3_mm": 124.4, "die_ko_4_mm": 76.2,
        "wedge_1_mm": 57.5, "wedge_2_mm": 66.5, "wedge_3_mm": 67.0, "wedge_4_mm": 51.5,
        "stopper_mm": 83.0, "feed_mm": 88.8, "feed_roll_psi": 51.0, "finger_clamp_psi": 43.0,
        "finger_1_cam1": 48.5, "finger_1_cam2": 44.5, "finger_2_cam1": 50.5, "finger_2_cam2": 46.5,
        "punch_die_gap_1": 2.2, "punch_die_gap_2": 2.0, "punch_die_gap_3": 1.8, "punch_die_gap_4": 1.5,
        "notes": "",
    },
    "MM-500-400-WS": {
        "description": '1/2" x 4.000" Weld Stud', "family": "MM-500-WS", "oal_in": 4.000, "wire_dia_mm": 12.70, "cutoff_in": 4.180,
        "die_ko_1_mm": 226.0, "die_ko_2_mm": 207.2, "die_ko_3_mm": 164.0, "die_ko_4_mm": 101.6,
        "wedge_1_mm": 58.0, "wedge_2_mm": 67.0, "wedge_3_mm": 67.5, "wedge_4_mm": 52.0,
        "stopper_mm": 110.0, "feed_mm": 117.2, "feed_roll_psi": 52.0, "finger_clamp_psi": 44.0,
        "finger_1_cam1": 49.0, "finger_1_cam2": 45.0, "finger_2_cam1": 51.0, "finger_2_cam2": 47.0,
        "punch_die_gap_1": 2.2, "punch_die_gap_2": 2.0, "punch_die_gap_3": 1.8, "punch_die_gap_4": 1.5,
        "notes": "Verify finger timing before run.",
    },
    "MM-500-500-WS": {
        "description": '1/2" x 5.000" Weld Stud', "family": "MM-500-WS", "oal_in": 5.000, "wire_dia_mm": 12.70, "cutoff_in": 5.190,
        "die_ko_1_mm": 279.6, "die_ko_2_mm": 256.8, "die_ko_3_mm": 203.6, "die_ko_4_mm": 127.0,
        "wedge_1_mm": 58.5, "wedge_2_mm": 67.5, "wedge_3_mm": 68.0, "wedge_4_mm": 52.5,
        "stopper_mm": 137.0, "feed_mm": 145.6, "feed_roll_psi": 53.0, "finger_clamp_psi": 45.0,
        "finger_1_cam1": 49.0, "finger_1_cam2": 45.0, "finger_2_cam1": 51.0, "finger_2_cam2": 47.0,
        "punch_die_gap_1": 2.2, "punch_die_gap_2": 2.0, "punch_die_gap_3": 1.8, "punch_die_gap_4": 1.5,
        "notes": "Long stud — run at 75% speed until 10 confirmed good.",
    },
    "MM-500-600-WS": {
        "description": '1/2" x 6.000" Weld Stud', "family": "MM-500-WS", "oal_in": 6.000, "wire_dia_mm": 12.70, "cutoff_in": 6.200,
        "die_ko_1_mm": 333.2, "die_ko_2_mm": 306.4, "die_ko_3_mm": 243.2, "die_ko_4_mm": 152.4,
        "wedge_1_mm": 59.0, "wedge_2_mm": 68.0, "wedge_3_mm": 68.5, "wedge_4_mm": 53.0,
        "stopper_mm": 164.0, "feed_mm": 174.0, "feed_roll_psi": 54.0, "finger_clamp_psi": 46.0,
        "finger_1_cam1": 49.5, "finger_1_cam2": 45.5, "finger_2_cam1": 51.5, "finger_2_cam2": 47.5,
        "punch_die_gap_1": 2.2, "punch_die_gap_2": 2.0, "punch_die_gap_3": 1.8, "punch_die_gap_4": 1.5,
        "notes": "Longest 1/2\". Supervisor sign-off required before full production run.",
    },
    # ═══════════════════════════════════════════
    # 9/16" FAMILY  wire 0.562" / 14.27mm
    # ═══════════════════════════════════════════
    "MM-562-200-WS": {
        "description": '9/16" x 2.000" Weld Stud', "family": "MM-562-WS", "oal_in": 2.000, "wire_dia_mm": 14.27, "cutoff_in": 2.165,
        "die_ko_1_mm": 124.0, "die_ko_2_mm": 113.2, "die_ko_3_mm": 89.4, "die_ko_4_mm": 50.8,
        "wedge_1_mm": 62.0, "wedge_2_mm": 72.0, "wedge_3_mm": 72.5, "wedge_4_mm": 56.0,
        "stopper_mm": 57.2, "feed_mm": 62.0, "feed_roll_psi": 55.0, "finger_clamp_psi": 46.0,
        "finger_1_cam1": 50.0, "finger_1_cam2": 46.0, "finger_2_cam1": 52.0, "finger_2_cam2": 48.0,
        "punch_die_gap_1": 2.5, "punch_die_gap_2": 2.2, "punch_die_gap_3": 2.0, "punch_die_gap_4": 1.8,
        "notes": "Standard baseline for 9/16\" family. Use MM-562 finger set only.",
    },
    "MM-562-250-WS": {
        "description": '9/16" x 2.500" Weld Stud', "family": "MM-562-WS", "oal_in": 2.500, "wire_dia_mm": 14.27, "cutoff_in": 2.675,
        "die_ko_1_mm": 151.8, "die_ko_2_mm": 139.0, "die_ko_3_mm": 110.2, "die_ko_4_mm": 63.5,
        "wedge_1_mm": 62.5, "wedge_2_mm": 72.5, "wedge_3_mm": 73.0, "wedge_4_mm": 56.5,
        "stopper_mm": 70.8, "feed_mm": 76.4, "feed_roll_psi": 56.0, "finger_clamp_psi": 47.0,
        "finger_1_cam1": 50.0, "finger_1_cam2": 46.0, "finger_2_cam1": 52.0, "finger_2_cam2": 48.0,
        "punch_die_gap_1": 2.5, "punch_die_gap_2": 2.2, "punch_die_gap_3": 2.0, "punch_die_gap_4": 1.8,
        "notes": "",
    },
    "MM-562-300-WS": {
        "description": '9/16" x 3.000" Weld Stud', "family": "MM-562-WS", "oal_in": 3.000, "wire_dia_mm": 14.27, "cutoff_in": 3.185,
        "die_ko_1_mm": 179.6, "die_ko_2_mm": 164.8, "die_ko_3_mm": 131.0, "die_ko_4_mm": 76.2,
        "wedge_1_mm": 63.0, "wedge_2_mm": 73.0, "wedge_3_mm": 73.5, "wedge_4_mm": 57.0,
        "stopper_mm": 84.4, "feed_mm": 90.8, "feed_roll_psi": 56.0, "finger_clamp_psi": 47.0,
        "finger_1_cam1": 50.5, "finger_1_cam2": 46.5, "finger_2_cam1": 52.5, "finger_2_cam2": 48.5,
        "punch_die_gap_1": 2.5, "punch_die_gap_2": 2.2, "punch_die_gap_3": 2.0, "punch_die_gap_4": 1.8,
        "notes": "",
    },
    "MM-562-400-WS": {
        "description": '9/16" x 4.000" Weld Stud', "family": "MM-562-WS", "oal_in": 4.000, "wire_dia_mm": 14.27, "cutoff_in": 4.195,
        "die_ko_1_mm": 235.2, "die_ko_2_mm": 216.4, "die_ko_3_mm": 172.2, "die_ko_4_mm": 101.6,
        "wedge_1_mm": 63.5, "wedge_2_mm": 73.5, "wedge_3_mm": 74.0, "wedge_4_mm": 57.5,
        "stopper_mm": 111.6, "feed_mm": 119.6, "feed_roll_psi": 57.0, "finger_clamp_psi": 48.0,
        "finger_1_cam1": 50.5, "finger_1_cam2": 46.5, "finger_2_cam1": 52.5, "finger_2_cam2": 48.5,
        "punch_die_gap_1": 2.5, "punch_die_gap_2": 2.2, "punch_die_gap_3": 2.0, "punch_die_gap_4": 1.8,
        "notes": "Verify finger timing before run.",
    },
    "MM-562-500-WS": {
        "description": '9/16" x 5.000" Weld Stud', "family": "MM-562-WS", "oal_in": 5.000, "wire_dia_mm": 14.27, "cutoff_in": 5.205,
        "die_ko_1_mm": 290.8, "die_ko_2_mm": 268.0, "die_ko_3_mm": 213.4, "die_ko_4_mm": 127.0,
        "wedge_1_mm": 64.0, "wedge_2_mm": 74.0, "wedge_3_mm": 74.5, "wedge_4_mm": 58.0,
        "stopper_mm": 138.8, "feed_mm": 148.4, "feed_roll_psi": 58.0, "finger_clamp_psi": 49.0,
        "finger_1_cam1": 51.0, "finger_1_cam2": 47.0, "finger_2_cam1": 53.0, "finger_2_cam2": 49.0,
        "punch_die_gap_1": 2.5, "punch_die_gap_2": 2.2, "punch_die_gap_3": 2.0, "punch_die_gap_4": 1.8,
        "notes": "Long stud — run at 75% speed until 10 confirmed good.",
    },
    "MM-562-600-WS": {
        "description": '9/16" x 6.000" Weld Stud', "family": "MM-562-WS", "oal_in": 6.000, "wire_dia_mm": 14.27, "cutoff_in": 6.215,
        "die_ko_1_mm": 346.4, "die_ko_2_mm": 319.6, "die_ko_3_mm": 254.6, "die_ko_4_mm": 152.4,
        "wedge_1_mm": 64.5, "wedge_2_mm": 74.5, "wedge_3_mm": 75.0, "wedge_4_mm": 58.5,
        "stopper_mm": 166.0, "feed_mm": 177.2, "feed_roll_psi": 59.0, "finger_clamp_psi": 50.0,
        "finger_1_cam1": 51.0, "finger_1_cam2": 47.0, "finger_2_cam1": 53.0, "finger_2_cam2": 49.0,
        "punch_die_gap_1": 2.5, "punch_die_gap_2": 2.2, "punch_die_gap_3": 2.0, "punch_die_gap_4": 1.8,
        "notes": "Supervisor sign-off required before full production run.",
    },
    "MM-562-800-WS": {
        "description": '9/16" x 8.000" Weld Stud', "family": "MM-562-WS", "oal_in": 8.000, "wire_dia_mm": 14.27, "cutoff_in": 8.225,
        "die_ko_1_mm": 457.6, "die_ko_2_mm": 422.8, "die_ko_3_mm": 337.8, "die_ko_4_mm": 203.2,
        "wedge_1_mm": 65.5, "wedge_2_mm": 75.5, "wedge_3_mm": 76.0, "wedge_4_mm": 59.5,
        "stopper_mm": 221.2, "feed_mm": 235.6, "feed_roll_psi": 61.0, "finger_clamp_psi": 52.0,
        "finger_1_cam1": 52.0, "finger_1_cam2": 48.0, "finger_2_cam1": 54.0, "finger_2_cam2": 50.0,
        "punch_die_gap_1": 2.5, "punch_die_gap_2": 2.2, "punch_die_gap_3": 2.0, "punch_die_gap_4": 1.8,
        "notes": "Longest 9/16\". Run at 70% speed. Supervisor sign-off required.",
    },
    # ═══════════════════════════════════════════
    # 5/8" FAMILY  wire 0.625" / 15.88mm
    # ═══════════════════════════════════════════
    "MM-625-200-WS": {
        "description": '5/8" x 2.000" Weld Stud', "family": "MM-625-WS", "oal_in": 2.000, "wire_dia_mm": 15.88, "cutoff_in": 2.180,
        "die_ko_1_mm": 129.2, "die_ko_2_mm": 118.4, "die_ko_3_mm": 94.0, "die_ko_4_mm": 50.8,
        "wedge_1_mm": 68.0, "wedge_2_mm": 79.0, "wedge_3_mm": 79.5, "wedge_4_mm": 62.0,
        "stopper_mm": 58.4, "feed_mm": 63.8, "feed_roll_psi": 61.0, "finger_clamp_psi": 51.0,
        "finger_1_cam1": 52.0, "finger_1_cam2": 48.0, "finger_2_cam1": 54.0, "finger_2_cam2": 50.0,
        "punch_die_gap_1": 2.8, "punch_die_gap_2": 2.5, "punch_die_gap_3": 2.2, "punch_die_gap_4": 2.0,
        "notes": "Heaviest wire on MM-14. Run at 80% speed until 25 confirmed good pieces.",
    },
    "MM-625-250-WS": {
        "description": '5/8" x 2.500" Weld Stud', "family": "MM-625-WS", "oal_in": 2.500, "wire_dia_mm": 15.88, "cutoff_in": 2.690,
        "die_ko_1_mm": 157.0, "die_ko_2_mm": 144.6, "die_ko_3_mm": 115.2, "die_ko_4_mm": 63.5,
        "wedge_1_mm": 68.5, "wedge_2_mm": 79.5, "wedge_3_mm": 80.0, "wedge_4_mm": 62.5,
        "stopper_mm": 72.0, "feed_mm": 78.2, "feed_roll_psi": 62.0, "finger_clamp_psi": 52.0,
        "finger_1_cam1": 52.0, "finger_1_cam2": 48.0, "finger_2_cam1": 54.0, "finger_2_cam2": 50.0,
        "punch_die_gap_1": 2.8, "punch_die_gap_2": 2.5, "punch_die_gap_3": 2.2, "punch_die_gap_4": 2.0,
        "notes": "",
    },
    "MM-625-300-WS": {
        "description": '5/8" x 3.000" Weld Stud', "family": "MM-625-WS", "oal_in": 3.000, "wire_dia_mm": 15.88, "cutoff_in": 3.200,
        "die_ko_1_mm": 184.8, "die_ko_2_mm": 170.8, "die_ko_3_mm": 136.4, "die_ko_4_mm": 76.2,
        "wedge_1_mm": 69.0, "wedge_2_mm": 80.0, "wedge_3_mm": 80.5, "wedge_4_mm": 63.0,
        "stopper_mm": 85.6, "feed_mm": 92.6, "feed_roll_psi": 62.0, "finger_clamp_psi": 52.0,
        "finger_1_cam1": 52.5, "finger_1_cam2": 48.5, "finger_2_cam1": 54.5, "finger_2_cam2": 50.5,
        "punch_die_gap_1": 2.8, "punch_die_gap_2": 2.5, "punch_die_gap_3": 2.2, "punch_die_gap_4": 2.0,
        "notes": "Standard baseline for 5/8\" family.",
    },
    "MM-625-400-WS": {
        "description": '5/8" x 4.000" Weld Stud', "family": "MM-625-WS", "oal_in": 4.000, "wire_dia_mm": 15.88, "cutoff_in": 4.210,
        "die_ko_1_mm": 240.4, "die_ko_2_mm": 222.6, "die_ko_3_mm": 178.0, "die_ko_4_mm": 101.6,
        "wedge_1_mm": 69.5, "wedge_2_mm": 80.5, "wedge_3_mm": 81.0, "wedge_4_mm": 63.5,
        "stopper_mm": 112.8, "feed_mm": 121.6, "feed_roll_psi": 63.0, "finger_clamp_psi": 53.0,
        "finger_1_cam1": 52.5, "finger_1_cam2": 48.5, "finger_2_cam1": 54.5, "finger_2_cam2": 50.5,
        "punch_die_gap_1": 2.8, "punch_die_gap_2": 2.5, "punch_die_gap_3": 2.2, "punch_die_gap_4": 2.0,
        "notes": "Verify finger timing before run.",
    },
    "MM-625-500-WS": {
        "description": '5/8" x 5.000" Weld Stud', "family": "MM-625-WS", "oal_in": 5.000, "wire_dia_mm": 15.88, "cutoff_in": 5.220,
        "die_ko_1_mm": 296.0, "die_ko_2_mm": 274.4, "die_ko_3_mm": 219.6, "die_ko_4_mm": 127.0,
        "wedge_1_mm": 70.0, "wedge_2_mm": 81.0, "wedge_3_mm": 81.5, "wedge_4_mm": 64.0,
        "stopper_mm": 140.0, "feed_mm": 150.6, "feed_roll_psi": 64.0, "finger_clamp_psi": 54.0,
        "finger_1_cam1": 53.0, "finger_1_cam2": 49.0, "finger_2_cam1": 55.0, "finger_2_cam2": 51.0,
        "punch_die_gap_1": 2.8, "punch_die_gap_2": 2.5, "punch_die_gap_3": 2.2, "punch_die_gap_4": 2.0,
        "notes": "Run at 75% speed until 10 confirmed good.",
    },
    "MM-625-600-WS": {
        "description": '5/8" x 6.000" Weld Stud', "family": "MM-625-WS", "oal_in": 6.000, "wire_dia_mm": 15.88, "cutoff_in": 6.230,
        "die_ko_1_mm": 351.6, "die_ko_2_mm": 326.2, "die_ko_3_mm": 261.2, "die_ko_4_mm": 152.4,
        "wedge_1_mm": 70.5, "wedge_2_mm": 81.5, "wedge_3_mm": 82.0, "wedge_4_mm": 64.5,
        "stopper_mm": 167.2, "feed_mm": 179.6, "feed_roll_psi": 65.0, "finger_clamp_psi": 55.0,
        "finger_1_cam1": 53.0, "finger_1_cam2": 49.0, "finger_2_cam1": 55.0, "finger_2_cam2": 51.0,
        "punch_die_gap_1": 2.8, "punch_die_gap_2": 2.5, "punch_die_gap_3": 2.2, "punch_die_gap_4": 2.0,
        "notes": "Supervisor sign-off required.",
    },
    "MM-625-800-WS": {
        "description": '5/8" x 8.000" Weld Stud', "family": "MM-625-WS", "oal_in": 8.000, "wire_dia_mm": 15.88, "cutoff_in": 8.250,
        "die_ko_1_mm": 462.8, "die_ko_2_mm": 430.0, "die_ko_3_mm": 344.8, "die_ko_4_mm": 203.2,
        "wedge_1_mm": 71.5, "wedge_2_mm": 82.5, "wedge_3_mm": 83.0, "wedge_4_mm": 65.5,
        "stopper_mm": 221.6, "feed_mm": 238.0, "feed_roll_psi": 67.0, "finger_clamp_psi": 57.0,
        "finger_1_cam1": 54.0, "finger_1_cam2": 50.0, "finger_2_cam1": 56.0, "finger_2_cam2": 52.0,
        "punch_die_gap_1": 2.8, "punch_die_gap_2": 2.5, "punch_die_gap_3": 2.2, "punch_die_gap_4": 2.0,
        "notes": "Run at 70% speed. Supervisor sign-off required.",
    },
    "MM-625-1000-WS": {
        "description": '5/8" x 10.000" Weld Stud', "family": "MM-625-WS", "oal_in": 10.000, "wire_dia_mm": 15.88, "cutoff_in": 10.270,
        "die_ko_1_mm": 574.0, "die_ko_2_mm": 533.8, "die_ko_3_mm": 428.4, "die_ko_4_mm": 254.0,
        "wedge_1_mm": 72.5, "wedge_2_mm": 83.5, "wedge_3_mm": 84.0, "wedge_4_mm": 66.5,
        "stopper_mm": 276.0, "feed_mm": 296.4, "feed_roll_psi": 68.0, "finger_clamp_psi": 58.0,
        "finger_1_cam1": 55.0, "finger_1_cam2": 51.0, "finger_2_cam1": 57.0, "finger_2_cam2": 53.0,
        "punch_die_gap_1": 2.8, "punch_die_gap_2": 2.5, "punch_die_gap_3": 2.2, "punch_die_gap_4": 2.0,
        "notes": "Longest part in shop. Run at 65% speed. Supervisor sign-off required before ANY production run.",
    },
}

# ── HELPERS ───────────────────────────────────────────────────────────
def get_family_key(part_number: str) -> str:
    """Extract family key from part number. MM-375-200-WS → MM-375-WS"""
    parts = part_number.split("-")
    if len(parts) >= 2:
        return f"MM-{parts[1]}-WS"
    return ""

def get_dia_code(part_number: str) -> str:
    """Extract diameter code. MM-375-200-WS → 375"""
    parts = part_number.split("-")
    return parts[1] if len(parts) >= 2 else ""

def _natural_key(s: str):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', s)]

ALL_PART_NUMBERS = sorted(SETPOINTS.keys(), key=_natural_key)
