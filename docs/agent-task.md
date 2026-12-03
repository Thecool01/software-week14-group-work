# Task #08 - Background-agent task for Issue #4 (design only)

> Author: Mark Yeriskin (role C). This is a hypothetical task card: no background agent is run
> and no paid agent access is used. Issue numbers assume the team creates Issue #3 (better feedback
> for duration > 120) and Issue #4 (regression test for 121 minutes) as in the practice slides.

## 1. Task card (what the agent receives)

```
TASK:   Issue #4 - add a regression test for a 121-minute booking request
REPO:   Thecool01/software-week14-group-work   (non-sensitive, fictional data only)
BASE:   main @ 72fbcd4 (update to the commit where Issue #3 is merged)
BRANCH: agent/issue-2-regression-test   (new branch created by the agent)

GOAL
Add one focused automated test proving that a 121-minute request:
  - is rejected (not available),
  - returns reasonCode DURATION_LIMIT via checkCommonAvailability(),
  - shows the improved message from Issue #3 (mentions 121, the 120-minute limit and the allowed range).
Also keep the boundaries green: 0 minutes -> invalid, 120 minutes -> accepted.
Prove that the fictional bookings are unchanged after the checks.
```

## 2. Boundaries

| Item | Allowed | Forbidden |
|------|---------|-----------|
| Files (write) | one new test file: `src/lib/duration121.regression.test.ts` | `src/lib/availability.ts`, `src/lib/availabilityExplanation.ts`, `src/lib/bookingInput.ts`, `src/lib/commonAvailability.ts`, `src/data/rooms.ts`, `package.json`, `package-lock.json`, `vitest.config.ts`, CI config, `.env*` |
| Files (read) | `src/**`, `README.md`, `package.json` | anything outside the repository |
| Commands | `git status/diff/log`, `git checkout -b`, `git add/commit`, `git push` to the agent branch only, `npm ci`, `npm test`, `npm run typecheck`, `npm run lint`, `npm run build` | `npm install <new package>`, push to `main`, `git push --force`, merging the PR, any deploy/publish command, `curl`/`wget` to external hosts |
| Data | fictional fixture only: room A101 from `src/data/rooms.ts` (bookings 09:00-10:00, 13:00-14:00, 17:00-18:00), simulated now 12:00 (`SIMULATED_NOW_MINUTES = 720`), e.g. start 14:00 + 121 min | real names, real accounts, production data |
| Secrets / prod | none are mounted; the agent never asks for them | API keys, tokens, passwords, production access |

## 3. Sandbox / runtime

- Isolated cloud container with a fresh clone of the repository, Node 22.22.2+ or 24.15.0+ (required by the test library, see README).
- No secrets or credentials in the environment; the agent token can push only to `agent/*` branches and open a **draft** PR, it cannot approve or merge.
- Network: only the npm registry during `npm ci`; everything else blocked.
- Limits: 20 minutes wall time, at most 3 "run tests -> fix test" iterations, then stop and report.

## 4. Required output

1. Branch `agent/issue-2-regression-test` pushed to the repository.
2. The diff (must contain only the allowed new test file).
3. Full logs of `npm test`, `npm run typecheck`, `npm run lint`, `npm run build` with exit codes.
4. A run of the new test against the **old** message showing it fails ("red before"), and against the new message showing it passes ("green after").
5. A draft pull request into `main` with: problem, changed files, test evidence, risks, `Closes #4`, label `tests`.

## 5. Stop conditions (agent must stop and report, not improvise)

- A forbidden file would need to change.
- A test outside the new file fails - do not "fix" production code.
- Anything asks for credentials, tokens, production access or deployment.
- The time or iteration limit is reached.

## 6. Human approval (merge gate)

1. A human reviewer from the team (not the person who started the agent) opens the draft PR.
2. Checks the diff: only the new test file, no secrets, no unrelated changes.
3. Re-runs `npm ci && npm test && npm run typecheck && npm run lint && npm run build` locally.
4. Confirms "red before / green after" and the acceptance criteria of Issue #4.
5. Leaves at least two comments, waits for answers, then **Approve** or **Request changes**.
6. Only after approval and green checks the PR is merged (branch rules on `main` require 1 approval); Issue #4 closes automatically.
7. The agent never deploys; deployment is not part of this task.

## 7. Rollback

1. Problem found before merge: close the PR and delete the agent branch; nothing reached `main`.
2. Problem found after merge: create a branch, `git revert <merge-commit>`, open a revert PR, get one approval, merge. No force push to `main`.
3. Re-open Issue #4 with a link to the revert PR and the failing evidence.
4. Since the agent never deploys, no production rollback is needed.

## 8. Risks and safeguards

| Risk | Safeguard |
|------|-----------|
| Agent changes booking logic so the test passes | write access only to one new test file; reviewer checks the diff |
| Message text drives the reason code: `getExplanationReasonCode()` maps `DURATION_LIMIT` with `startsWith('Booking cannot be longer')` | the test must assert both the message and `reasonCode === 'DURATION_LIMIT'`, so a wording change that breaks the mapping fails the test |
| Secret leak | no secrets in the sandbox; `.env*` forbidden and git-ignored |
| Supply-chain change | `package.json` and lock file forbidden; `npm ci` uses the existing lock file |
| Unreviewed merge | agent cannot merge; branch rules require a human approval |
| Fake or invented results | logs must show real commands and exit codes; reviewer re-runs the checks |
| Runaway cost / loop | 20-minute limit, 3 iterations, then stop |
