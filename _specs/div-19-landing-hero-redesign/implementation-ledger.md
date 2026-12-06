---
status: closed
approved_by: null
approved_at: null
---
# Implementation Ledger: Landing Page Hero Redesign (DIV-19)

## 1. Approved Basis
- Spec: `_specs/div-19-landing-hero-redesign/spec.md` (approved 2026-12-06T13:45:52Z)
- Design: `_specs/div-19-landing-hero-redesign/design.md` (approved 2026-12-06T13:51:38Z)
- Tasks: `_specs/div-19-landing-hero-redesign/tasks.md` (approved 2026-12-06T13:52:55Z)
- Branch: `div-19-landing-hero-redesign`

## 2. Task Evidence
| Task ID | Result | Verification Command | Notes |
|---------|--------|----------------------|--------|
| T-001   | PASS | `pytest tests/test_landing.py` | Red first: 5 failed, 1 passed (regression guard). After hero text + `id="features"`: 6 passed. |
| T-002   | PASS | `pytest tests/test_landing.py` | Red first: 2 failed (`test_dashboard_stats`, `test_dashboard_categories`), 7 passed (the no-images guard passes before the change). After `.dash` markup replaced the mock card: 9 passed. |
| T-003   | PASS | `pytest tests/test_landing.py` | Red first: `test_dashboard_not_hidden_in_css` failed (old `.hero-visual { display: none }`). After CSS rewrite: 10 passed. Removed `.mock-*`, hero grid, `.hero-title em`; `.btn-ghost` untouched. |
| T-004   | PASS | `pytest` + browser check | Full suite 11 passed. Headless Chrome screenshots at 320, 375, 768, 1000, 1280, 1920px (narrow widths via iframes, since headless Chrome cannot go below ~500px): hero centered on white, dashboard visible, three stat cards in one row, no horizontal scroll or clipping seen. Found at 320px: mid-word breaks ("₹18,24 / 0", "Transaction / s") and 4-line title. Fixed by adding a `max-width: 380px` tier in `static/css/style.css` (T-003 scope), re-checked at 320px, `pytest` still 11 passed. Not checked: real touch devices, browsers other than Chrome. A scripted overflow measurement did not report back, so no-horizontal-scroll rests on the screenshots. |

## 3. Cumulative Validation
| Check | Command | Result | Timestamp |
|-------|---------|--------|-----------|
| Tests | `pytest` | PASS (11 passed) | 2026-12-06T13:55:42Z |

## 4. Blockers
- None
