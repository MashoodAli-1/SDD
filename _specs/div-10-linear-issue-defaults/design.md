---
status: approved
approved_by: Mashhood Ali
approved_at: 2026-09-10T19:45:00Z
---
# Design Document: Update linear-issue-writer Defaults

## 1. Context
The `linear-issue-writer` skill is responsible for creating issues in Linear. Currently, it does not specify the status, priority, or assignee, leaving them to workspace defaults. This design introduces a mandatory "Discovery" step before issue creation to ensure consistency and immediate actionability.

## 2. Architecture
The change is purely a modification of the agent's instructions in the `SKILL.md`. No new files or external systems are required. The agent's execution flow will be updated to include an explicit ID resolution step.

## 3. Data Model
No changes to the data model. We are utilizing existing Linear entities:
- `User` (resolved by name)
- `IssueStatus` (resolved by name)
- `Priority` (resolved by name)

## 4. Interfaces and Contract Impact
**Interface Change**: Update `.agents/skills/linear-issue-writer/SKILL.md`.

**Modified Execution Process**:
1. **ID Resolution (New Step)**:
   - Use `get_user(query="Mashhood Ali")` to resolve the User UUID.
   - Use `list_issue_statuses` to find the UUID where `name == "Todo"`.
   - Use `list_issue_labels` or the relevant priority lookup tool to find the UUID where `name == "High"`.
2. **Issue Creation**:
   - Call `create_issue` passing the resolved `assigneeId`, `statusId`, and `priorityId`.

## 5. Security
No security impact. The agent uses the existing authenticated Linear MCP connection.

## 6. Observability
The agent will be instructed to report the resolved IDs in the chat before final creation to provide transparency.

## 7. Delivery and Recovery
The change is a single file edit to a markdown skill. Recovery involves reverting the edit to the previous version of `SKILL.md`.

## 8. Traceability Table
| REQ-ID | Solution | Test Target |
|--------|----------|-------------|
| REQ-001| Mandatory "ID Resolution" step added to the Execution process using `get_user` and `list_*` tools. | Manual verification of tool calls in session log. |
| REQ-002| Update `create_issue` call parameters to include resolved UUIDs for status, priority, and assignee. | Manual verification of created ticket in Linear. |
