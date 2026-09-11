# Tasks: Privacy Policy Page (`privacy-policy-page`)

**Status**: `approved`
**Design Reference**: `_specs/privacy-policy-page/design.md`
**approved_by**: Mashhood Ali
**approved_at**: 2026-09-11T12:28:53Z

## Task List

### Task 1: Implement Privacy Policy Route [Completed]
- **Description**: Add the `/privacy` route to `app.py` that renders the `privacy.html` template.
- **Requirement Mapping**: `REQ-001`, `REQ-002`
- **Design Section**: 2.1 Backend (Routing)
- **Allowed Edit Scope**: `app.py`
- **Test-First Target**: Create a test case in `tests/test_routes.py` (or equivalent) that asserts `GET /privacy` returns a 200 status code.
- **Verification**: `pytest tests/test_routes.py`

### Task 2: Create Privacy Policy Template [Completed]
- **Description**: Create `templates/privacy.html` extending `base.html`. Implement the structured layout including the Header, TOC, and the five required legal sections with placeholder text.
- **Requirement Mapping**: `REQ-003`, `REQ-004`, `REQ-005`, `REQ-006`
- **Design Section**: 2.2 Frontend (Template)
- **Allowed Edit Scope**: `templates/privacy.html`
- **Test-First Target**: Verify that the route from Task 1 now renders a page containing the string "Privacy Policy" and all five section headings.
- **Verification**: `curl -I http://localhost:5001/privacy` (or manual browser check)

### Task 3: Implement Page-Specific Styling [Completed]
- **Description**: Add an internal `<style>` block to `templates/privacy.html` to implement the `max-width` constraint, centered alignment, and TOC styling.
- **Requirement Mapping**: `REQ-007`
- **Design Section**: 2.3 Styling (UX/Readability)
- **Allowed Edit Scope**: `templates/privacy.html`
- **Test-First Target**: Verify via browser developer tools that the `.legal-container` has a `max-width` of 800px and is centered.
- **Verification**: Manual browser check.

## Dependencies
- Task 2 depends on Task 1.
- Task 3 depends on Task 2.
