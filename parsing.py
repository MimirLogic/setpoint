"""
SetPoint — Part Number Parsing (Gemini)
Mimir Logic LLC

Interprets operator input ("3/8 x 2", "375 200", "MM-500-300") into a valid
part number, using Gemini with structured JSON output.

Design rules:
  - temperature=0 for deterministic, repeatable resolution (this drives a
    physical machine setup — we do not want creative answers).
  - The model NEVER has final authority. Whatever it returns is checked
    against the known part list here. A hallucinated or off-list answer is
    forced to confidence="none" and part_number=None. The UI then gates on
    confidence before loading anything.
  - No API key -> deterministic exact-match fallback. The tool still works
    offline for operators who type the exact part number.

Returns: {"part_number": str | None, "confidence": "high|medium|low|none",
          "message": str}
"""

from __future__ import annotations

import os
import json
import logging
import re

from data import ALL_PART_NUMBERS

logger = logging.getLogger("setpoint.parsing")

GEMINI_MODEL = "gemini-2.5-flash"

_FENCE_RE = re.compile(r"^```[a-z]*\n?(.*?)```$", re.DOTALL | re.IGNORECASE)


def _strip_fences(text: str) -> str:
    """Remove markdown ```json code fences that some model versions add."""
    m = _FENCE_RE.match(text.strip())
    return m.group(1).strip() if m else text.strip()

_SYSTEM_PROMPT = f"""You are SetPoint, a setup assistant for Mimir Metals cold heading operations.
Interpret the operator's input and identify the single correct part number.

Valid part numbers ({len(ALL_PART_NUMBERS)} total):
{json.dumps(ALL_PART_NUMBERS, indent=2)}

Part number format: MM-[dia]-[length]-WS
  dia codes:    250=1/4", 312=5/16", 375=3/8", 500=1/2", 562=9/16", 625=5/8"
  length codes: 3-digit hundredths of an inch, e.g. 200=2.000", 150=1.500",
                1000=10.000"

Rules:
  - Return part_number ONLY if it exactly matches one in the list above.
  - If the input is ambiguous or you are not sure, set part_number to null,
    set confidence to "low" or "none", and put a short clarifying question
    in message. Do NOT guess. A wrong part number causes scrap or a machine
    crash, so it is always better to ask than to guess.

Respond with JSON only:
{{"part_number": "MM-375-200-WS" or null,
  "confidence": "high" | "medium" | "low" | "none",
  "message": "clarification if needed, empty string if confident"}}

Examples:
  "3/8 x 2"               -> MM-375-200-WS  (high)
  "375 200"               -> MM-375-200-WS  (high)
  "quarter inch one inch" -> MM-250-100-WS  (high)
  "five eighths ten"      -> MM-625-1000-WS (high)
  "MM-500-300"            -> MM-500-300-WS  (high)
  "a long one"            -> null           (none, ask which size)
"""


def _exact_match(user_input: str) -> dict:
    cleaned = user_input.strip().upper()
    if cleaned in ALL_PART_NUMBERS:
        return {"part_number": cleaned, "confidence": "high", "message": ""}
    return {
        "part_number": None,
        "confidence": "none",
        "message": "Enter the exact part number (e.g. MM-375-200-WS) or use Browse.",
    }


def _enforce_known_part(result: dict) -> dict:
    """Defense in depth: never let an off-list answer through, whatever the model said."""
    pn = result.get("part_number")
    if pn not in ALL_PART_NUMBERS:
        return {
            "part_number": None,
            "confidence": "none",
            "message": result.get("message") or "Could not match a known part. Try Browse.",
        }
    # Normalize confidence to the allowed set.
    if result.get("confidence") not in {"high", "medium", "low", "none"}:
        result["confidence"] = "low"
    result.setdefault("message", "")
    return result


def parse_part_number(user_input: str) -> dict:
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        return _exact_match(user_input)

    try:
        from google import genai
        from google.genai import types

        response_schema = types.Schema(
            type=types.Type.OBJECT,
            properties={
                "part_number": types.Schema(type=types.Type.STRING, nullable=True),
                "confidence": types.Schema(
                    type=types.Type.STRING,
                    enum=["high", "medium", "low", "none"],
                ),
                "message": types.Schema(type=types.Type.STRING),
            },
            required=["confidence", "message"],
        )

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=user_input,
            config=types.GenerateContentConfig(
                system_instruction=_SYSTEM_PROMPT,
                temperature=0,
                max_output_tokens=256,
                response_mime_type="application/json",
                response_schema=response_schema,
            ),
        )
        raw = (response.text or "").strip()
        if not raw:
            raise ValueError("Gemini returned empty response")
        parsed = json.loads(_strip_fences(raw))
        return _enforce_known_part(parsed)

    except json.JSONDecodeError as exc:
        logger.warning("Gemini non-JSON output — %s", exc)
        return {
            "part_number": None,
            "confidence": "none",
            "message": "Could not read the lookup result. Enter the exact part number.",
        }
    except Exception:
        # Never leak provider exceptions to the floor UI. Log detail, fall back.
        logger.exception("Gemini parse failed; falling back to exact match")
        return _exact_match(user_input)
