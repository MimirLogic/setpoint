# CLAUDE.md — SetPoint

**Project:** SetPoint — Intelligent Setup Agent for Cold Heading Operations
**Owner:** Brian James Gaynor · Mimir Logic LLC
**Machine:** MM-14 (Jern Yao JBF-30B4SUL), 4-station bolt former, Mimir Metals (clean-room test factory)

SetPoint is the first deployable module of ShopBrain. Operator enters a part
number (or a natural-language description); SetPoint returns the full setup
packet: blueprint, progression print, tooling list, and machine setpoints.

---

## Working agreement

- **Plan first.** Before writing or changing code, state the plan and wait for
  my go-ahead. I own product direction; you write the code.
- Keep modules **small and single-purpose**. `app.py` is UI only — no business
  logic, no Drive calls, no model calls.
- Touch the **fewest files** necessary. Don't refactor unrelated code.
- This tool sets up a **physical machine**. A wrong number is scrap or a crash.
  When in doubt, fail safe and surface a warning rather than guess.

---

## Architecture (Google ecosystem)

| Concern | Choice |
|---|---|
| UI | Streamlit |
| Inference | **Gemini** (`google-genai`), structured JSON, temperature 0 |
| Prints/progressions | **Google Drive API** (service account) + **poppler** render |
| Data backend | **Version-controlled Python** (`data.py`) — source of truth |
| Deploy | **Cloud Run** (container installs poppler, secrets via Secret Manager) |

### File responsibilities
- `app.py` — Streamlit UI + page flow only.
- `data.py` — `SETPOINTS`, `TOOLING`, `FAMILY_MAP`, and the `get_family_key` /
  `get_dia_code` helpers. The setup book. Treated as safety-critical data.
- `parsing.py` — Gemini part-number resolution. Already validates the model's
  answer against the known part list (defense in depth).
- `validation.py` — `validate_setpoints()` (load-time invariants) and
  `check_short_feed()` (runtime guardrail). Import the guardrail from here;
  do not redefine it elsewhere.
- `drive.py` — Drive download + PDF render + the `render_drive_pdf` UI helper.
- `tests/` — invariant and parsing tests.

---

## Non-negotiable safety rules

1. **Validate setpoints at startup.** `app.py` must call
   `validation.validate_setpoints(SETPOINTS)` before serving. If it raises,
   the data is wrong — do not work around it, fix the data.
2. **Guardrail fails closed.** `check_short_feed` returns True (warn) when feed
   or stopper data is missing. Never report "safe" on absent data.
3. **Gate on confidence.** `parse_part_number` returns a `confidence` field.
   `app.py` must require confidence == "high" to auto-load; anything lower asks
   the operator to confirm the matched part before showing setpoints.
4. **Escape dynamic text in HTML.** Anything interpolated into
   `st.markdown(..., unsafe_allow_html=True)` (notes, descriptions, tool IDs)
   must be passed through `html.escape()`. Assume any field could become
   externally sourced later.
5. **No secrets in the repo.** Service-account JSON and API keys live in env /
   Secret Manager. `.gitignore` excludes `.env` and `*credential*.json`.
6. **Sort part numbers naturally,** not lexically (so 1000 sorts after 250 within
   a family). Use a digit-aware sort key for `ALL_PART_NUMBERS` and dropdowns.

---

## Do NOT

- Do **not** add websockets/SSE. SetPoint is request/response. (Live machine
  telemetry is a future ShopBrain feature, not this app.)
- Do **not** move setpoints into Google Sheets. Setpoints stay in code, behind
  validation. Sheets may later hold soft data only (e.g. live tool status).
- Do **not** leak provider/credential exception text to the UI. Log detail,
  show a short generic message.
- Do **not** render PDFs without poppler in the runtime — that's why the
  AI Studio prototype couldn't pull prints. The Dockerfile installs it.

---

## Dependencies (requirements.txt target)

```
streamlit>=1.35.0
google-genai>=0.3.0
google-auth>=2.29.0
google-api-python-client>=2.130.0
pdf2image>=1.17.0
Pillow>=10.0.0
```
Remove `anthropic` and the unused `requests` / `base64` imports from the old build.

## Environment variables
- `GEMINI_API_KEY` — Gemini API key (or `GOOGLE_API_KEY`).
- `GOOGLE_SERVICE_ACCOUNT_JSON` — service-account JSON string (Secret Manager on Cloud Run).

## Definition of done for the Saturday session
- App boots, runs `validate_setpoints` clean, loads a known part end-to-end.
- A low-confidence input asks for confirmation instead of auto-loading.
- Blueprint + progression both use `render_drive_pdf` (identical fallbacks).
- `tests/test_validation.py` and `tests/test_parsing.py` pass.
