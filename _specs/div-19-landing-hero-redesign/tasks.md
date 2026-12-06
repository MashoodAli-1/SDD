---
status: approved
approved_by: Mashhood Ali
approved_at: 2026-12-06T13:52:55Z
---
# Tasks: Landing Page Hero Redesign (DIV-19)

| ID | Status | Requirements | Design Ref | Depends On | Allowed Edit Scope | Test First | Focused Verification |
|----|--------|--------------|-------------|------------|--------------------|------------|---------------------|
| T-001 | complete | REQ-001, REQ-002 (markup), REQ-005, REQ-006 | Section 2 (Markup: badge, title, subtitle, actions, `id="features"`), Section 8 | - | `templates/landing.html` (hero text block and `id="features"` only), `tests/test_landing.py` (new) | `tests/test_landing.py`: `test_hero_copy`, `test_hero_old_copy_removed`, `test_hero_structure`, `test_hero_button_links`, `test_features_anchor`, `test_other_sections_unchanged` | `pytest tests/test_landing.py` |
| T-002 | complete | REQ-003, NFR-001 | Section 2 (Markup: `.dash` dashboard), Section 8 | T-001 | `templates/landing.html` (replace `mock-card` with `.dash` inside `.hero-visual`), `tests/test_landing.py` | `tests/test_landing.py`: `test_dashboard_stats`, `test_dashboard_categories`, `test_hero_has_no_images_or_scripts` | `pytest tests/test_landing.py` |
| T-003 | complete | REQ-002 (style), REQ-004, REQ-006 (styles), NFR-002 | Section 2 (Styles), Section 8 | T-002 | `static/css/style.css` (hero and mock-card blocks, new `:root` variables, responsive block), `tests/test_landing.py` | `tests/test_landing.py`: `test_dashboard_not_hidden_in_css` | `pytest tests/test_landing.py` |
| T-004 | complete | All REQs, NFR-002, NFR-003 | Section 8 (browser checks), Section 7 | T-003 | None (verification only; any fix goes back into T-001 to T-003 within their scope) | None (the pytest suite already exists from T-001 to T-003) | `pytest`, then a browser check at 320, 375, 768, 1280 and 1920px against the target image |

## Notes
- `test_other_sections_unchanged` is a regression guard. It passes before the change and must still pass after it, so it does not show a red-first failure.
- Only `.mock-*`, the hero grid rules and `.hero-title em` are removed from the CSS. `.btn-ghost` stays untouched.
- T-004 reports the pytest result and the visual checks separately. Pytest cannot confirm the look.
