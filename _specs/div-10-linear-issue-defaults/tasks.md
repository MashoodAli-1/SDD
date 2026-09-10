---
status: approved
approved_by: Mashhood Ali
approved_at: 2026-09-10T19:55:00Z
---
# Tasks: Update linear-issue-writer Defaults

| ID | Status | Requirements | Design Ref | Depends On | Allowed Edit Scope | Test First | Focused Verification |
|----|--------|--------------|-------------|------------|--------------------|------------|---------------------|
| T-001 | complete | REQ-001 | Section 4 | - | `.agents/skills/linear-issue-writer/SKILL.md` | N/A | Verify "ID Resolution" step is added to Execution process. |
| T-002 | complete | REQ-002 | Section 4 | T-001 | `.agents/skills/linear-issue-writer/SKILL.md` | N/A | Verify `create_issue` call includes resolved UUIDs for status, priority, and assignee. |
