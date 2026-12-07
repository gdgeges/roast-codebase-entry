# Staging - One Line, No Mercy: Roast Your Codebase

- Competition slug: u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2
- Bounty: https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2
- Prize: $2 pool split over 5 places ($0.73 / $0.50 / $0.35 / $0.25 / $0.17), free entry (entry_fee null, verified from the requirements 2026-12-07)
- Deadline: 2026-12-07 23:50 CST (2026-12-07T15:50:00Z)
- Rounds: 1 round, final 2026-12-07 23:50 CST
- Submissions so far: 0 (at task time)
- Repo to create: gdgeges/roast-codebase-entry (public, created after the opening 2026-12-06T19:48:25Z)
- Status: built locally, NOT submitted. No GitHub repo created, nothing signed, no wallet touched. No local git repo initialized in this folder; init it when the repo is created.

## Winning entry (one sentence, 135 characters, gate 1-180)

The README says 'just run setup.sh', and setup.sh is 600 lines long, calls three other setup scripts, and ends by printing 'good luck'.

Chosen by an internal tournament (6 candidates; logs in LESSONS.md and the main.py docstring). main.py writes it to /output/entry.txt; verified locally: one sentence, 135 chars, byte-identical across two runs.

## Files in this folder (commit these, in this state)

- main.py - the hand-in program (entrypoint)
- README.md - with the three live make.fun badges for gdgeges/roast-codebase-entry (pattern copied verbatim from the competition's requirements readme_template)
- LICENSE - MIT
- LESSONS.md - tournament log
- .makefun/owner.json - {"wallet": "CLBvuPPAWV91ZydrH6CyAtpVn7pa8ixk1GQMncTuSiCk"}
- STAGING.md - this file

## Kit check (2026-12-07 ~04:20 CST)

Command: node cli/makefun.mjs check --kit <kit dir> --repo <this dir> --worktree
(kit: ~/workspace/makefun-hunt/kit-u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2-kit)

Result: 4 passed, 1 failed, 14 skipped, 5 checked at submission.
Passed: competition_open, snapshot, license_osi (MIT), entrypoint
(main.py at the root selects python3.13, accepted by the competition).
The only failure is transcripts_present: no transcript bundle was
given, as expected at this stage - the bundle is made by the later
step from the build session, then check is re-run with --transcripts.
The 5 at-submission items (repo_public, repo_owner, repo_created_after_open,
commit_in_repo, duplicate_snapshot) can only pass once the GitHub repo
exists and the commit is pushed; they are the submission step, not a
build defect.

## Bundle + kit check — 2026-12-07 04:34 CST (hunt run 03:48, revision pass applied)
- Revision pass (reviser d4c3c7f2): 2 EDIT-tool passes over the entrypoint, outputs verified byte-identical to the builder baselines. Local git repo: revision-pass commit + muse-usage.jsonl commit (builder + reviser + parent rows, 4 usage records).
- Bundle: transcripts.tar.gz 443508 bytes, sha256 74f3c4c96fad5a85695f1509d1abce6e3eeb8e215b266353235a0c9869187ab5; committed as HEAD 208ceac88c6474917543d651f51f8018a3ea3dfa.
- Kit check with transcripts: **FULL PASS — 14 passed, 0 failed, 5 skipped, 5 checked at submission**. thinking_revised PASSED (main.py from 2 write/edit messages); thinking_priced PASSED (4 usage records); thinking_in_window PASSED (all 345 timestamps inside the competition window).
- Repo name for the freeze step: gdgeges/roast-codebase-entry. Deadline: 2026-12-07 23:50 CST. Freeze: 2026-12-07 21:50 CST.
- Status: READY TO SUBMIT (local state). Remaining steps are hers / main-chat browser work: create the GitHub repo in her Chrome (About Website = bounty link, topic makefun, verify About + topics + .makefun/owner.json via GitHub API), fill the make.fun form to the pending-signature page, she signs with Phantom. Do NOT sign or touch the wallet here.
