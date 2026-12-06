---
status: approved
approved_by: Mashhood Ali
approved_at: 2026-12-06T13:45:52Z
---
# Requirements Document: Landing Page Hero Redesign (DIV-19)

## 1. Introduction
This story restyles the landing page hero section so it matches the supplied target design (attached to Linear issue DIV-19). The hero changes from a left-aligned two-column layout to a centered, stacked layout with new copy, two filled dark buttons, and a dashboard-style mockup with three stat cards and a category breakdown. The change is visual polish only. The mockup is static and uses no real data.

## 2. Goals and Non-Goals
### Goals
- The hero visually matches the target image: layout, copy, colours, buttons, badge and dashboard mockup.
- The dashboard mockup is visible and keeps the same layout on small screens.
- The rest of the page is unchanged.

### Non-Goals
- Real data or backend logic for the dashboard values.
- Changes to the nav bar, features section, CTA section (including its "Join thousands of people…" copy) or footer, apart from the `features` anchor in REQ-005.
- Font changes. The site's existing fonts stay.
- The "How it works" section (tracked separately as DIV-20).
- New routes, scripts, images or external resources.

## 3. Actors and Terms
- **Visitor**: Any unauthenticated person viewing the landing page at `/`.
- **Hero**: The first section of `templates/landing.html`, below the nav bar.
- **Dashboard mockup**: The static window graphic in the hero with stat cards and category bars.
- **Target design**: The image attached to DIV-19 ("Target design (Image 1)").

## 4. Assumptions, Dependencies, and Open Questions
### Assumptions
- A1: The target image is the source of truth for copy, layout and colours. Nothing is added beyond it.
- A2: The existing nav bar is unchanged. It is only cropped out of the target image.
- A3: The hero background is pure white, as in the target image. The sections below keep their current backgrounds.
- A4: On small screens, "keep the design consistent" means the dashboard keeps the same arrangement as on desktop (three stat cards in one row, with the category card below), scaled to fit.
- A5: The dashboard text and numbers stay visible and are not hidden from assistive technology. Small-text colours (badge, "+12% vs last", "43% remaining") may be slightly adjusted from the image where needed for legibility, as long as they still look like the target. The headline green matches the target.
### Dependencies
- Existing site fonts and colour variables.
- DIV-20 will later change the "See how it works" link target.
### Open Questions
- [ ] At the narrowest widths (about 320px), if the three stat cards cannot fit legibly in one row, may they stack? (Non-blocking; A4 applies until answered.)
- [ ] Is the A5 colour adjustment for small text acceptable, or must every colour match the image exactly? (Non-blocking.)

## 5. Requirements

### REQ-001: Hero copy matches the target design
**User Story:** As a visitor, I want the hero to carry the new messaging, so that I understand what the product offers.

#### Acceptance Criteria
- When a visitor requests `/`, the system shall show a badge reading "Free to use · No credit card needed".
- When a visitor requests `/`, the system shall show the heading "Track every rupee." followed on a second line by "Know where it goes."
- When a visitor requests `/`, the system shall show the subtitle "Spendly helps you log expenses, spot patterns, and stay on budget — without the spreadsheet headache."
- When a visitor requests `/`, the system shall show two buttons labelled "Create free account" and "See how it works".
- The system shall not show the old hero copy ("Personal Finance Tracker", "Know where your money goes", "Start tracking free"), or a "Sign in" button inside the hero.

#### Contract Impact
Public page content changes (SSR template `landing.html`).

### REQ-002: Centered layout and visual style
**User Story:** As a visitor, I want a clean centered hero, so that the page looks polished.

#### Acceptance Criteria
- The system shall centre the badge, heading, subtitle and buttons in a single column, with the dashboard mockup below them.
- The system shall render the hero on a white background.
- The system shall render the badge as a pill with a light green background and a small green dot before the text.
- The system shall render "Track every rupee." in near-black and "Know where it goes." in green, both in the site's existing heading font and not italic.
- The system shall render both buttons as filled dark buttons with rounded corners, side by side.

#### Contract Impact
Public page styling changes.

### REQ-003: Dashboard mockup
**User Story:** As a visitor, I want to see a preview of the product, so that I can picture using it.

#### Acceptance Criteria
- The system shall show a light grey rounded window with three small dots (red, yellow, green) at its top left.
- The system shall show three stat cards in one row:
  - "This month", "₹18,240", "+12% vs last" (red).
  - "Budget left", "₹6,760", "43% remaining" (green).
  - "Transactions", "34", "this month" (grey).
- The system shall show a category card below the stat cards with three labelled progress bars, in this order: Food (amber, about 75%), Travel (blue, about 50%), Bills (purple, about 38%).
- The system shall not show per-category amounts in the category card.
- The system shall use static values only.

#### Contract Impact
Public page content changes.

### REQ-004: Responsive behaviour
**User Story:** As a visitor on a phone, I want the hero to look the same as on desktop, so that the design stays consistent.

#### Acceptance Criteria
- While the viewport is 375px, 768px or 1280px wide, the system shall show the dashboard mockup (it is no longer hidden below 900px).
- While the viewport is narrower than desktop, the system shall keep the same arrangement as on desktop, scaled to fit (see A4).
- While the viewport is between 320px and 1920px wide, the system shall not cause horizontal scrolling and shall not clip or overlap hero text.

#### Contract Impact
Public page behaviour on small screens changes.

### REQ-005: Button destinations
**User Story:** As a visitor, I want the buttons to take me somewhere useful, so that I can sign up or learn more.

#### Acceptance Criteria
- When a visitor activates "Create free account", the system shall navigate to `/register`.
- When a visitor activates "See how it works", the system shall scroll to the features section, which gets `id="features"`.

#### Contract Impact
Adds an anchor id to the features section. The link target will change under DIV-20.

### REQ-006: Rest of the page unchanged
**User Story:** As a maintainer, I want the change limited to the hero, so that nothing else regresses.

#### Acceptance Criteria
- The system shall keep the nav bar, features cards, CTA section and footer visually unchanged, apart from the `id="features"` anchor.
- The system shall keep the existing fonts.

#### Contract Impact
None

### Non-Functional Requirements
- NFR-001: The change shall add no new images, scripts, fonts or external requests.
- NFR-002: No horizontal scroll between 320px and 1920px viewport widths.
- NFR-003: `pytest` shall pass, with new tests covering REQ-001, REQ-003 and REQ-005.
