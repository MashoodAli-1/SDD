---
name: sdd-policy
description: SDD artifact policy for new stories
---

Canonical new-story sequence:
  spec.md → design.md → tasks.md → implementation-ledger.md

Do not create status.md, implementation-plan.md, plan-tracking.md, approvals.md,
or workflow-state.json for new stories.

spec/design/tasks frontmatter:
  status: draft | approved_by: null | approved_at: null
Set approved only after Mashhood Ali explicitly approves the complete artifact.

A requirements change invalidates design+tasks until reapproved.
A technical-approach change invalidates tasks until reapproved.
Changing only task execution status (pending/in_progress/complete) does not
require reapproval.

implementation-ledger.md: status active, approval fields stay null, closed only
after completion gate. It is evidence, not a back door to change scope.

Phase gates:
- no design until spec approved
- no tasks.md until design approved
- no implementation until all three approved
- ledger before production edits

Preserve any historical _specs/ with old names; ask before migrating them.
