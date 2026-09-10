---
status: approved
approved_by: Mashhood Ali
approved_at: 2026-09-10T19:30:00Z
---
# Requirements Document: Update linear-issue-writer Defaults

## 1. Introduction
This story updates the `linear-issue-writer` skill to ensure that every issue created is immediately actionable. Instead of relying on workspace defaults, the skill will dynamically resolve and apply specific status, priority, and assignee values.

## 2. Goals and Non-Goals
### Goals
- Automate the triaging of issues created by the agent.
- Ensure all new issues are assigned to the CTO (Mashhood Ali).
- Maintain robustness by resolving IDs dynamically rather than hardcoding UUIDs.

### Non-Goals
- Creating a configuration file for these defaults.
- Modifying the `spec-writer` or `design-architect` skills.

## 3. Actors and Terms
- **Actor**: `linear-issue-writer` (The Agent Skill).
- **Linear MCP**: The interface used to interact with the Linear API.
- **UUID**: Universally Unique Identifier used by Linear for entities like Users and Statuses.

## 4. Assumptions, Dependencies, and Open Questions
### Assumptions
- A user named "Mashhood Ali" exists in the Linear workspace.
- A status named "Todo" and a priority named "High" exist in the workspace.
### Dependencies
- Access to `linear-server` MCP tools (`list_teams`, `list_issue_statuses`, `get_user`, etc.).

## 5. Requirements

### REQ-001: Dynamic ID Resolution
**User Story:** As a CTO, I want the agent to find the correct IDs for my workspace automatically, so that the skill remains functional even if IDs change.

#### Acceptance Criteria
- When initializing the issue creation process, the system shall fetch the UUID for the "Todo" status.
- When initializing the issue creation process, the system shall fetch the UUID for "High" priority.
- When initializing the issue creation process, the system shall fetch the UUID for the user "Mashhood Ali".

#### Contract Impact
None

### REQ-002: Applied Issue Defaults
**User Story:** As a CTO, I want every issue created by the skill to be correctly categorized and assigned, so that I can begin work immediately without manual triaging.

#### Acceptance Criteria
- When creating an issue, the system shall use the resolved "Todo" UUID for the status field.
- When creating an issue, the system shall use the resolved "High" UUID for the priority field.
- When creating an issue, the system shall use the resolved User UUID for the assignee field.

#### Contract Impact
None