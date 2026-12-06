# Tasks: Landing Page Hero Update (`landing-page-hero-update`)

**Status**: `approved`
**Design Reference**: `_specs/landing-page-hero-update/design.md`
**approved_by**: Mashhood Ali
**approved_at**: 2026-09-11T19:44:37Z

## Task List

### Task 1: Define Color Palette and Global Styles [Completed]
- **Description**: Add the new semantic CSS variables (`--color-food`, `--color-travel`, `--color-bills`, `--accent-green`) to `:root` in `static/css/style.css` and implement the premium hover effect for CTA buttons.
- **Requirement Mapping**: `REQ-012`, `REQ-013`
- **Design Section**: 2.1 CSS Variables & Global Styles
- **Allowed Edit Scope**: `static/css/style.css`
- **Test-First Target**: Verify that the new variables are present in the CSS file and that buttons exhibit the "lift" effect on hover.
- **Verification**: Manual browser check.

### Task 2: Update Landing Page Copy and CTAs [Completed]
- **Description**: Update the badge, main title (with accent span), subtitle, and CTA buttons in `templates/landing.html` to match the spec. Implement the smooth scroll link to `#features`.
- **Requirement Mapping**: `REQ-001` through `REQ-006`, `REQ-011`
- **Design Section**: 2.2 Landing Page Template (HTML)
- **Allowed Edit Scope**: `templates/landing.html`
- **Test-First Target**: Verify all copy matches the spec exactly and "See how it works" scrolls to the features section.
- **Verification**: Manual browser check.

### Task 3: Implement Dashboard Mockup Visuals [Completed]
- **Description**: Replace the `.mock-card` in `templates/landing.html` with the new `.dashboard-mockup`. Implement the stat grid (3 cards) and the category breakdown (progress bars) using the new CSS variables.
- **Requirement Mapping**: `REQ-007` through `REQ-010`
- **Design Section**: 2.2 Landing Page Template (HTML)
- **Allowed Edit Scope**: `templates/landing.html`
- **Test-First Target**: Verify that the mockup renders the correct stat values and category colors as specified.
- **Verification**: Manual browser check.

### Task 4: Implement Responsive Layout for Mockup [Completed]
- **Description**: Update the CSS media queries in `static/css/style.css` to ensure the `.stat-grid` stacks vertically on screens smaller than 900px.
- **Requirement Mapping**: `REQ-014`
- **Design Section**: 2.4 Responsive Design
- **Allowed Edit Scope**: `static/css/style.css`
- **Test-First Target**: Verify that the dashboard stat cards stack vertically on mobile viewports (320px).
- **Verification**: Manual browser check.

## Dependencies
- Task 2 and 3 depend on Task 1.
- Task 4 depends on Task 3.
