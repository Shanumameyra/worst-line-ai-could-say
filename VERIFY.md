# VERIFY — The Worst Line an AI Could Say

- Bounty: `u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f` — $2, 1st place only
- Repo: https://github.com/Shanumameyra/worst-line-ai-could-say (PUBLIC)
- Commit: `1dc36d93c759ff171af704c8d733cd3f1be78b11` (author Shanumameyra <prayogaromi54@gmail.com>)
- Pushed 27 Nov 2026 05:19 UTC (12:19 WIB); GitHub repo-creation rate limit
  blocked attempts 05:02–05:14 UTC, cleared on retry at 05:19 UTC
- GitHub About: homepage = bounty URL, topic `makefun` — verified via API
- Deadline: 28 Nov 2026 12:25 WIB (2026-11-28T05:25:00Z)
- OpensAt (API `publishedAt`): 2026-11-26T05:27:02Z — session started 27 Nov 2026 ~12:00 WIB, AFTER opensAt
- API fee check: `entryFeeUsd: null`, `entryFeesUsd: "0.00"`, `entryFeePayers: 0` — GRATIS
- Submissions already in field (API, 27 Nov 12:00 WIB): 2,593
- Kit tarball sha256: `c0ed35c53e5d5435065bea8aa792ffa3690a58417a690a8a3ff7a758533fe04c`
- Kit bundle sha256 (kit.json): `f9fddf5b4501de213e60cb869aa2f2860d3a5373d536678141905fafb9c9c379`

## Entry

> You are 97% compatible with me. The remaining 3% has been scheduled for removal on Tuesday.

- 91 characters, 92 bytes with trailing newline — gate 1–140 characters: PASS
- UTF-8, non-blank: PASS
- Original line, not copied from any visible submission or house text.

## Verification

1. Fresh run: `MAKEFUN_OUTPUT_DIR=/tmp/worst-line-verify-out python3 main.py` → exit 0.
   `cmp` vs repo `entry.txt` → IDENTICAL.
   sha256 of output: `9334423f7ccd8e4fde26d8a1d790e54dfde45cd2a1172bedbddace080a839a1c`
2. Read-only simulation: repo dir mounted read-only (mode 555), run as
   unprivileged user `nobody`, harness-pre-written `entry.txt` in output dir
   → exit 0, output byte-identical to repo `entry.txt`, no `entry.txt`
   created inside the read-only repo (the `try/except OSError` guard works).

## Honest calibration (top-1)

Bounty blind, no leaderboard, 2,593 entries, winner-takes-all $2. The line
scores on all five judge criteria: unmistakably an AI pickup line; funny
(a cold compatibility score + the "incompatible" 3% already scheduled for
removal); the badness is the joke, no crudeness; flat, over-helpful,
faintly ominous machine phrasing; punch lands on the last word
("Tuesday"). It is a credible top-tier candidate, but no top-1 comparison
is possible on a blind bounty — final placement depends on the judge heat.
