# BUILD-REPORT — u-rainaaprilia-indonesia-in-one-line-13ce195d

- Slug: u-rainaaprilia-indonesia-in-one-line-13ce195d
- Title: Indonesia in One Line
- Deadline: 2026-12-08 00:00 CST (entries_close 2026-12-07T16:00:00Z)
- Prize: $2 (escrowed, Solana mainnet)
- Status: BUILT, pushed, awaiting coordinator bundle + submit

## entry.txt (209 chars, single line)

Sunrise over Bromo's sea of mist, rendang still warm from a Padang stall, and a Komodo dragon blinking at you from pink sand — Indonesia isn't a trip, it's the place your camera roll finally stops lying about.

## Requirements check

- entry_fee: null (free) — quota endpoint confirms `"entry_fee": null`
- quota: can_submit true, day cap 5 left, total max null, hard limit 40 left, entries_made 0
- Gate (competition.yaml): /output/entry.txt must be UTF-8 text, 1–280 chars, not only whitespace. Ours: 209 chars, single line. PASS (verified by running main.py)
- Kit: downloaded from https://make.fun/c/<slug>/kit (8,747,468 bytes), extracted to kits/u-rainaaprilia-indonesia-in-one-line-13ce195d-kit/
- Repo layout: main.py (entrypoint, writes /output/entry.txt), LICENSE (MIT), README.md (3 live badges, all HTTP 200), entry.txt (produced output), prompt.txt

## kit check (node cli/makefun.mjs check --worktree)

4 passed, 1 failed, 14 skipped, 5 checked at submission.
- Failed: transcripts_present — no transcript bundle yet; the coordinator creates the bundle at submit time. Not a build defect.
- Skipped: all thinking/* transcript checks (no bundle passed to check).
- At submission (deferred): repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot — repo is now public at the URL below, created after opening (2026-12-05T16:00Z), commit pushed.
- Note from check: "there is no local grade of this competition, the server grades every entry" — no grade-local run applies.

## Repo

- URL: https://github.com/tongsang199712-cyber/makefun-u-rainaaprilia-indonesia-in-one-line-13ce195d
- Commit SHA: 8e8a2e81f8cf838d7277b72ccdeb07642a7ee6da
- Remote HEAD verified identical via git ls-remote.
- `git ls-files`: LICENSE, README.md, entry.txt, main.py, prompt.txt
