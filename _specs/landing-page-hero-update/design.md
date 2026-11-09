# Design: Landing Page Hero Update (`landing-page-hero-update`)

**Status**: `approved`
**Spec Reference**: `_specs/landing-page-hero-update/spec.md`
**approved_by**: Mashhood Ali
**approved_at**: 2026-09-11T19:44:07Z

## 1. Architecture Decisions
The update will be purely focused on the presentation layer. I will use a combination of HTML structure updates in the Jinja2 template and CSS variable additions to maintain a clean, maintainable style sheet.

## 2. Implementation Plan

### 2.1 CSS Variables & Global Styles
- **File**: `static/css/style.css`
- **Change**: Add new semantic color variables to `:root` for the dashboard categories and a specific green for the title accent.
- **Proposed Variables**:
  ```css
  --accent-green: #1a472a; /* Existing --accent, but explicitly mapped for the title */
  --color-food: #f59e0b;   /* Orange */
  --color-travel: #3b82f6;  /* Blue */
  --color-bills: #a855f7;   /* Purple */
  ```
- **Requirement Mapping**: `REQ-013`.

### 2.2 Landing Page Template (HTML)
- **File**: `templates/landing.html`
- **Copy Updates**: Update the badge, title, subtitle, and CTA buttons exactly as per the spec.
- **Title Styling**: Wrap "Know where it goes" in a `<span>` with a specific class (e.g., `.text-accent`) to apply the green color.
- **Visual Mockup Update**: 
  - Remove the current `.mock-card`.
  - Implement a `.dashboard-mockup` container with `aria-hidden="true"`.
  - Inside, create a `.stat-grid` containing three `.stat-card` elements (This month, Budget left, Transactions).
  - Below the grid, implement a `.category-breakdown` section with `.category-row` elements containing a label, a `.progress-track`, and a `.progress-bar` styled with the new CSS variables.
- **Requirement Mapping**: `REQ-001` through `REQ-010`.

### 2.3 Interactivity & Polish
- **Smooth Scroll**: Add an `id="features"` to the features section. Update the "See how it works" button to be a link: `<a href="#features" class="btn-ghost">`.
- **Premium Hover**: Add a hover state to `.btn-primary` and `.btn-ghost` using a combination of `transform: translateY(-2px)` and an increased `box-shadow`.
- **Requirement Mapping**: `REQ-011`, `REQ-012`.

### 2.4 Responsive Design
- **Mobile Layout**: Update the CSS media queries. When `max-width: 900px`, change `.stat-grid` from `grid-template-columns: repeat(3, 1fr)` to `grid-template-columns: 1fr` to stack the cards vertically.
- **Requirement Mapping**: `REQ-014`.

## 3. Test Strategy
- **Manual Verification**:
  - **Visual Audit**: Compare the rendered page against the design image in Linear.
  - **Copy Check**: Verify all text matches the spec exactly.
  - **Interactivity**: Click "See how it works" and verify smooth scroll to the features section.
  - **Responsiveness**: Use browser dev tools to verify the vertical stack of stat cards at 320px width.
- **Automated Target**: Since this is purely visual, no functional tests are required, but I will verify that the page still loads with a 200 OK status.

## 4. Alternative Considered
**Option**: Using an actual image for the dashboard mockup.
**Decision**: Rejected.
**Reasoning**: A CSS-based mockup is more performant, scales perfectly on high-DPI screens, and allows for the "premium" hover effects and transitions that an image cannot provide. It also keeps the project lightweight.
