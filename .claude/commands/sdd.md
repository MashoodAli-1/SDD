---
name: sdd
description: Run the SDD pipeline phase gates
---

# SDD Pipeline

After a ticket is confirmed, execute the following sequence:

1. **Spec**: Run `spec-writer`. Wait for `spec.md` approval.
2. **Review (Optional)**: Run `grill-me` or `junior-to-senior` on the spec if requested.
3. **Design**: Run `design-architect`. Wait for `design.md` approval.
4. **Tasks**: Run `design-architect` to derive tasks. Wait for `tasks.md` approval.
5. **Implement**: Run `implementer`.
6. **Validate**: Run the required validation commands from `AGENTS.md`.

Stop at every approval gate. Do not skip to the next phase without explicit approval.
