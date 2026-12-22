<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. Security baseline as built

- Status: accepted
- Date: 2026-12-22
- Supersedes: [0001](0001-security-baseline-and-protected-main.md)

## Context

ADR 0001 stated a baseline that the repository does not fully have. Read against the files and the repository settings on
the date above: Dependabot covers GitHub Actions only (there is no Python requirements file to update); two of the three
workflows declare `permissions: read-all` at the top and narrow it per job; CodeQL analyzes the `actions` language only;
the ruleset requires the status check `analyze (actions)` and does not mention CI; and a pull request needs no approving
review. This record describes only what exists.

## Decision

1. Every GitHub Action is pinned to a full commit SHA with its tag in a comment, and every checkout step sets
   `persist-credentials: false`. `ci.yml` declares `permissions: contents: read` at the top; `codeql.yml` and `scorecard.yml`
   declare `read-all` at the top and grant `security-events: write` (and, for Scorecard, `id-token: write`) to their one job.
2. `scorecard.yml` runs on pushes to `main`, on branch-protection changes and on demand, and publishes the Scorecard result.
   `codeql.yml` runs CodeQL for the `actions` language on pull requests to `main`, on pushes to it and on demand, as a
   workflow and not as the repository's "default setup". `ci.yml` runs the index check and the tests on pull requests to
   `main`, on pushes to it and on demand.
3. `dependabot.yml` proposes monthly updates for GitHub Actions. Dependabot security updates, secret scanning and push
   protection are enabled in the repository settings.
4. `SECURITY.md` names a private reporting channel and response times.
5. The default branch is protected by the ruleset `protect-default-branch`, active, with no bypass actor: no deletion, no
   non-fast-forward update, linear history, signed commits, and a pull request (squash only, stale approvals dismissed on
   push, review threads resolved, zero approving reviews required) whose branch passes the status check `analyze (actions)`
   and is up to date.
6. This record adds no workflow and changes no setting; it corrects the description.

## Alternatives considered

- Editing 0001 to match the repository: rejected, an ADR records what was decided at the time; the correction is a new record
  that supersedes it (0001 gets one line of status and nothing else).
- GitHub's CodeQL "default setup": rejected in 0001 and still, because Scorecard does not score it without a merged pull
  request.
- Requiring a second reviewer: rejected, there is one maintainer; faking approval would misstate the review process.
- Making `ci` a required status check, and adding CodeQL for Python now that `scripts/` and `tests/` exist: open, a decision
  for the maintainer; neither is claimed here.

## Consequences

- Scorecard checks that remain structurally low are stated, not hidden: Code-Review and Contributors (one maintainer),
  Fuzzing, Maintained (age of the repository), and Branch-Protection above the single-maintainer tier. CII-Best-Practices
  stays at zero until the project is registered.
- Until `ci` is a required check, a pull request can merge with the index check red; the CI result is visible, not enforced.
