# Design: Privacy Policy Page (`privacy-policy-page`)

**Status**: `approved`
**Spec Reference**: `_specs/privacy-policy-page/spec.md`
**approved_by**: Mashhood Ali
**approved_at**: 2026-09-11T12:28:19Z

## 1. Architecture Decisions
The implementation will follow the existing Flask SSR pattern. Since this is a static content page, no database interaction or complex state management is required.

## 2. Implementation Plan

### 2.1 Backend (Routing)
- **File**: `app.py`
- **Change**: Add a new route for the privacy policy.
- **Signature**:
  ```python
  @app.route("/privacy")
  def privacy():
      return render_template("privacy.html")
  ```
- **Requirement Mapping**: `REQ-001`, `REQ-002`.

### 2.2 Frontend (Template)
- **File**: `templates/privacy.html`
- **Structure**:
  - Extends `base.html`.
  - **Title Block**: Sets `<title>Privacy Policy — Spendly</title>`.
  - **Content Block**:
    - Wraps all content in a `.legal-container` div.
    - **Header**: `<h1>Privacy Policy</h1>` followed by `<p class="last-updated">Last Updated: September 11, 2026</p>`.
    - **TOC**: A `<ul>` with anchor links (e.g., `<a href="#collection">Information We Collect</a>`).
    - **Sections**: Five sections using `<h2>` with corresponding `id` attributes (e.g., `<h2 id="collection">Information We Collect</h2>`).
    - **Placeholder Content**: Professional placeholder text for each section.
- **Requirement Mapping**: `REQ-003`, `REQ-004`, `REQ-005`, `REQ-006`.

### 2.3 Styling (UX/Readability)
- **Method**: Internal `<style>` block within `privacy.html` to maintain focus and avoid polluting the global `style.css` for a single-use layout.
- **Key Styles**:
  ```css
  .legal-container {
      max-width: 800px;
      margin: 0 auto;
      padding: 3rem 1rem;
      font-size: 1.1rem;
      color: var(--ink-soft);
  }
  .legal-container h1 { font-family: var(--font-display); margin-bottom: 0.5rem; }
  .last-updated { color: var(--ink-muted); font-size: 0.9rem; margin-bottom: 2rem; }
  .toc { background: var(--paper-warm); padding: 1.5rem; border-radius: var(--radius-md); margin-bottom: 3rem; }
  .toc ul { list-style: none; }
  .toc a { color: var(--accent); font-weight: 500; }
  .toc a:hover { text-decoration: underline; }
  .legal-section { margin-bottom: 2.5rem; }
  .legal-section h2 { font-family: var(--font-display); margin-bottom: 1rem; color: var(--ink); }
  ```
- **Requirement Mapping**: `REQ-007`.

## 3. Test Strategy
- **Manual Verification**: 
  - Navigate to `/privacy` $\rightarrow$ Verify 200 OK and no redirect to login.
  - Check layout $\rightarrow$ Verify content is centered and max-width is $\approx 800\text{px}$.
  - Test TOC $\rightarrow$ Click each link and verify the page jumps to the correct section.
- **Automated Target**: A new pytest case in `tests/test_routes.py` to assert that `/privacy` returns a 200 status code.

## 4. Alternatives Considered
**Option**: Adding `.legal-container` and associated styles to `static/css/style.css`.
**Decision**: Rejected. 
**Reasoning**: The layout requirements (constrained width, specific TOC styling) are unique to legal documents. Adding them to the global stylesheet increases the CSS bundle size for every page in the app. An internal style block in the template is cleaner and adheres to the "Smallest reasonable change" principle.
