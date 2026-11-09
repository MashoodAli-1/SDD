# Specification: Landing Page Hero Update (`landing-page-hero-update`)

**Status**: `approved`
**Ticket**: [DIV-18](https://linear.app/divescale/issue/DIV-18/update-landing-page-hero-section-to-match-new-design)
**approved_by**: Mashhood Ali
**approved_at**: 2026-09-11T19:41:55Z

## 1. Goal
Update the landing page hero section to match the new design, featuring updated copy and a detailed, dashboard-style visual mockup to better communicate the app's value proposition.

## 2. User Stories
### 2.1 Value Communication
As a **New Visitor**, I want to see a clear, professional value proposition and a visual representation of the product's capabilities, so that I can quickly understand how Spendly helps me manage my finances.

### 2.2 Direct Action
As a **New Visitor**, I want clear options to either start an account or learn more about the features, so that I can enter the product funnel immediately.

## 3. Functional Requirements

### 3.1 Copy Updates
- **REQ-001**: The hero badge text shall be updated to: "Free to use · No credit card needed".
- **REQ-002**: The main title shall be updated to: "Track every rupee. Know where it goes."
- **REQ-003**: The phrase "Know where it goes" within the title shall be styled in the application's accent green.
- **REQ-004**: The subtitle shall be updated to: "Spendly helps you log expenses, spot patterns, and stay on budget — without the spreadsheet headache."
- **REQ-005**: The primary CTA button text shall be: "Create free account".
- **REQ-006**: The secondary CTA button text shall be: "See how it works".

### 3.2 Visual Overhaul (Dashboard Mockup)
- **REQ-007**: The existing `mock-card` shall be replaced with a dashboard-style visual representation.
- **REQ-008**: The mockup shall include three stat cards with the following static values:
    - **This month**: ₹18,240 (+12% vs last)
    - **Budget left**: ₹6,760 (43% remaining)
    - **Transactions**: 34 (this month)
- **REQ-009**: Below the stat cards, a "Category" breakdown section shall be implemented with progress bars for:
    - **Food** (Orange)
    - **Travel** (Blue)
    - **Bills** (Purple)
- **REQ-010**: The dashboard mockup shall be marked as `aria-hidden="true"` to ensure it is treated as a visual asset rather than interactive data.

### 3.3 Interactions & UX
- **REQ-011**: Clicking the "See how it works" button shall trigger a smooth scroll to the "Features" section of the landing page.
- **REQ-012**: CTA buttons shall implement a subtle "lift" effect (`translateY` and box-shadow) on hover to provide a premium feel.

### 3.4 Technical Constraints
- **REQ-013**: Category colors (Orange, Blue, Purple) shall be defined as new semantic CSS variables in `:root` to ensure consistency.
- **REQ-014**: On mobile screens, the dashboard stat cards shall stack vertically to maintain legibility.

## 4. Acceptance Criteria

| ID | Criterion | Given/When/Then |
| :--- | :--- | :--- |
| **AC-001** | Copy Accuracy | **Given** the landing page is loaded, **Then** the badge, title, subtitle, and buttons match the specified text exactly. |
| **AC-002** | Visual Fidelity | **Given** the landing page is rendered, **Then** the hero section visually matches the provided design image, including the dashboard mockup. |
| **AC-003** | Title Styling | **Given** the main title is rendered, **Then** "Know where it goes" is styled in green. |
| **AC-004** | Responsive Layout | **Given** the page is viewed on a mobile device, **Then** the dashboard stat cards stack vertically and the layout remains legible. |
| **AC-005** | CTA Behavior | **Given** the "See how it works" button is clicked, **Then** the page smoothly scrolls to the Features section. |
| **AC-006** | UI Polish | **Given** the user hovers over a CTA button, **Then** a subtle lift effect is observed. |

## 5. Non-Functional Requirements
- **NFR-001**: The new hero assets shall not increase the page's Largest Contentful Paint (LCP) by more than $100\text{ms}$.
- **NFR-002**: The responsive layout shall be tested and verified down to a width of 320px.

## 6. Open Questions
- *None. All behavior and constraints have been defined.*
