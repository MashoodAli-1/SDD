---
name: ship-pr
description: Review, validate, and create PR
---

# Ship

1. **Review**: Run `review-current-branch`.
2. **Gate**: If any CRITICAL or HIGH findings exist, stop and report them.
3. **Validate**: Run all required validation commands from `AGENTS.md`.
4. **PR**: Run `create-pr-from-current-branch`.
5. **Linear**: Comment the PR URL on the Linear issue.
6. **Done**: Do not mark the issue as "Done" unless explicitly asked.
