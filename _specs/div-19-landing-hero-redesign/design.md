---
status: approved
approved_by: Mashhood Ali
approved_at: 2026-12-06T13:51:38Z
---
# Design Document: Landing Page Hero Redesign (DIV-19)

## 1. Context
`landing()` (`app.py:11`) renders `templates/landing.html`, which extends `base.html`. The hero is the first `<section class="hero">` (lines 7–62). Its styles are in `static/css/style.css` (Hero and Mock card blocks, ~L123–260, and the responsive block at the end of the file). Nothing else uses the `hero-*` or `mock-*` classes. The nav bar is sticky and sits in `base.html`; it is not touched. The site fonts (DM Serif Display, DM Sans) and colour variables already exist in `:root`.

No route, Python or `base.html` change is needed. This is a template + CSS change plus a new test file.

## 2. Architecture
**Markup (`templates/landing.html`)** — replace the hero section content only:
- `<section class="hero">` becomes a full-width white band. Inside it, `.hero-inner` holds the badge, title, subtitle and actions, centered. `.hero-visual` (the dashboard) stays inside the hero, below `.hero-inner`.
- Badge: `<div class="hero-badge">Free to use · No credit card needed</div>`. The green dot is a CSS `::before`, so the text stays plain.
- Title: `<h1 class="hero-title">Track every rupee.<br><span class="hero-title-accent">Know where it goes.</span></h1>`. This replaces the `<em>` markup.
- Subtitle: the approved text, in `.hero-subtitle`.
- Actions: `<a href="{{ url_for('register') }}" class="btn-primary">Create free account</a>` and `<a href="#features" class="btn-primary">See how it works</a>`.
- Dashboard (`.dash`):
  - `.dash-dots`: three `<span aria-hidden="true">` dots (red, yellow, green).
  - `.dash-stats`: three `.dash-stat` cards. Each has `.dash-stat-label`, `.dash-stat-value` and `.dash-stat-note`. The notes use the modifiers `--down` (red, "+12% vs last"), `--good` (green, "43% remaining") and none (grey, "this month").
  - `.dash-cats`: one card with three `.dash-cat-row` rows (label plus `.dash-bar-track` containing `.dash-bar`). Widths use inline `style="width: …%"`, the same pattern the old mock used. Modifiers `--food`, `--travel`, `--bills` set the colour: Food 75%, Travel 50%, Bills 38%.
- The features section gets `id="features"`. Nothing else in the file changes.

**Styles (`static/css/style.css`)**
- Remove the old hero grid rules, `.hero-title em`, and all `.mock-*` rules. Keep `.btn-ghost` untouched (now unused, but removing it is outside this story).
- `.hero`: `background: var(--paper-card)` (#fff), centered text, padding about 5rem 2rem 4rem.
- `.hero-inner`: `max-width: 720px`, centered. `.hero-visual`: `max-width: 1000px`, centered, with top margin.
- `.hero-badge`: pill, sentence case (no uppercase or letter-spacing), mint background, dark green text, `::before` dot.
- `.hero-title`: same display font, not italic. `.hero-title-accent` uses the headline green.
- `.hero-actions`: centered, wraps. Inside the hero, `.btn-primary` gets a slightly larger size and `--radius-md` corners, scoped as `.hero-actions .btn-primary` so other buttons are unaffected.
- New colour variables in `:root`: `--hero-green` (#4aa37f, headline and dot), `--hero-green-text` (darker, about #2e7d5b, for small green text, per A5), and three bar colours (amber, blue, purple). Red text reuses `--danger`.
- Dashboard: `.dash` has a light grey background, `--radius-lg` corners, a border and padding. `.dash-stats` is `grid-template-columns: repeat(3, 1fr)` at **all** widths. Stat and category cards are white with a soft border.
- Responsive: delete `.hero-visual { display: none }` and the hero grid collapse. Under 600px, reduce the padding and font sizes in the dashboard so the three cards stay in one row (A4). Grid children get `min-width: 0` and text may wrap inside a card, so nothing clips or overflows at 320px.

## 3. Data Model
None. All values are static markup.

## 4. Interfaces and Contract Impact
- Public SSR page `/` changes: hero copy, structure and styles (REQ-001 to REQ-004).
- New in-page anchor `#features` (REQ-005). DIV-20 will repoint the "See how it works" link later.
- No route, signature or URL changes.

## 5. Security
No user input, no new endpoints, no scripts. All text is static, so there is no escaping concern.

## 6. Observability
None needed for static markup.

## 7. Delivery and Recovery
Ships as a normal commit on a feature branch (the `implementer` skill creates it). Rollback is a revert of that commit. No migrations.

## 8. Traceability Table
| REQ-ID | Solution | Test Target |
|--------|----------|-------------|
| REQ-001 | New hero copy and markup in `landing.html`; old copy removed | `tests/test_landing.py::test_hero_copy`, `::test_hero_old_copy_removed` |
| REQ-002 | Centered white hero, pill badge with dot, accent span, filled buttons (CSS) | `::test_hero_structure` (accent span present, no `<em>`); visual match checked in the browser (not testable in pytest) |
| REQ-003 | `.dash` markup with 3 stat cards and 3 category bars, static values | `::test_dashboard_stats`, `::test_dashboard_categories` (values, order, no per-category amounts) |
| REQ-004 | Hide rule removed; 3-column grid kept at all widths; small-screen sizing | `::test_dashboard_not_hidden_in_css` (CSS has no `display: none` for the dashboard); widths 320/375/768/1280/1920 checked in the browser |
| REQ-005 | Hero links to `register` and `#features`; `id="features"` added | `::test_hero_button_links`, `::test_features_anchor` |
| REQ-006 | Only the hero section and the `id` change | `::test_other_sections_unchanged` (features cards and CTA text still present); nav, footer and fonts checked in the browser |
| NFR-001 | Markup and CSS only | `::test_hero_has_no_images_or_scripts` |
| NFR-002 | `min-width: 0`, wrapping text, no fixed widths | Browser check at 320px and 1920px |
| NFR-003 | New test file | `pytest` |
