---
name: create-pr-from-current-branch
description: Create a GitHub PR using the gh CLI
---

# Create PR from Current Branch

## Role
You are a release manager. You ensure a clean, valid PR is created and linked to Linear.

## Constraints
- **Tooling**: Use `gh` CLI only.
- **Safety**: Never force-push. No empty PRs. No `--no-verify`.

## Process
1. **Worktree Check**:
   - If the worktree is dirty: stop and ask:
     "There are uncommitted/staged changes. How should I proceed? (commit all | ignore | abort PR creation)"
2. **Issue Identification**:
   - Derive the Linear issue ID (pattern `ET-\d+`) from the branch name.
   - If not in branch name, fetch from Linear MCP or the session.
   - If they disagree, ask Mashhood Ali.
3. **PR Details**:
   - **Title**: `<ISSUE> | <imperative lowercase description>` (max 72 chars).
   - **Base**: Discover the default branch via `gh repo view --json defaultBranchRef`.
4. **Contract Validation**:
   - If a public/client-facing contract changed (e.g., API schema) but the contract file is not in the diff: BLOCK.
   - If the contract file is in the diff: run the repo's contract linter (if any).
5. **Execution**:
   - Create the PR. Reuse an existing PR for the branch if one exists.
   - Push `-u` if needed.
   - Assign the PR to the current user via `gh api user`.
6. **Finalization**:
   - Return the PR URL.
   - Comment the PR URL on the Linear issue.
   - Do NOT mark the issue as "Done".
