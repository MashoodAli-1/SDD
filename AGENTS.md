---
name: repo-policy
description: Coding, testing, and validation rules for expense-tracker
---

# Repository Policy: expense-tracker

**Partner Name:** Mashhood Ali

## General Principles
- Correctness over speed.
- Smallest reasonable change.
- YAGNI (You Ain't Gonna Need It).
- No silent assumptions; ask if unclear.

## Stack
- Language: Python 3
- Framework: Flask
- Testing: pytest

## Validation & Quality Gate
All work is incomplete until the following validation commands pass successfully:
- `pytest`

If a required check cannot complete, start the reply with:
`Incomplete: required validation did not finish successfully.`
followed by a **Validation Blockers** section:
- Command: <command>
- Stage: <stage>
- Error: <error>
- Cause: <cause>
- Next Action: <next action>

## Development Workflow
- **TDD**: Use Test-Driven Development for features and bugfixes. Never delete failing tests.
- **Typing/Linting**: Match existing codebase patterns. No new typing/lint suppressions without a site-specific reason.
- **Secrets**: Never hardcode secrets. Use environment variables or existing config patterns.
- **Public Contract**: This application uses server-side rendering (SSR). If any public-facing behavior changes, ensure all relevant templates and views are updated.

## Skills Reference
All SDD skills must reference this `AGENTS.md` for validation commands and quality standards.
