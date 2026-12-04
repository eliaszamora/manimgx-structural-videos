# ManimGX infrastructure audit — 2026-12-04

Scope: repository tree and targeted source/log inspection; not a line-by-line audit of every historical lesson. Do not treat a past successful run as universal visual approval.

| Area | Evidence | Status / decision |
|---|---|---|
| visual_v3/layout.py | bounded boxes, chrome, board_rows; used by successful flexure_design R2 | reuse; smoke test exact operations |
| visual_v3/graphics.py | section, compatibility, force arrows, pairs, phi; R6.1 render and sampled review | reuse with regression tests; open visual findings remain |
| flexure_design/scene.py | successful run 47036424167; 30 beats; full render | baseline native smoke case, not certified universally |
| cordova_413_414/scene.py | R2 and R5 same unknown shape ID at FadeIn; fresh chrome did not resolve | isolate panels, equations, combined scenes and preflight; no new full render until evidence |
| qa/test_mechanics.py | 8 tests pass in R5; section model separately passes | maintain, extend after diagnosis |
| Ubuntu | R4 apt timeout on 26.04; R5 successful setup on 24.04 | pin 24.04, shared bounded conditional setup |
| renderer packages | exact R5 installation log | lock Python distributions; OS packages and runner images still not bit-reproducible |
| audio | Kokoro em_alex .98, prior R2 complete | no audio in diagnostics; audio transitive lock pending |
| historical directories | lesson_rc, lesson_v2, visual_v3, studio_v3/v6, portal, pilot_inflection, motion_canvas, flexure_design | preserve; no blanket migration or deletion |

## Diagnosis protocol
Each case runs in a separate native process with fresh objects. Baseline, primitives, nested groups, repeat content, discarded temporary objects, first panel alone, first equations alone, static add, full FadeIn, same with preflight, first two beats. Then unique panel states, all equations, all compositions with/without preflight. Save logs, exit, exact last beat, video, sampled frame and contact sheet. A native PASS is not a layout or visual PASS. The diagnostic workflow never installs Kokoro or starts full production. Failures are recorded without stopping other probes. The class workflow now includes a quick native gate before preview.

## Exit conditions
1. Establish minimal reproducible failure and compare baseline; confirm fix by running same probes. 2. All components and composition sequences pass with unchanged layout thresholds. 3. Review all preview states at mobile scale; resolve engineering inconsistencies and warnings. 4. Only then trigger narrated 1080p60 candidate and audit. Pending until CI evidence.


## GX-1 evidence
23/27 probes passed; chapter 15/1 fails in equations-only and full compositions regardless of preflight. 12/12 distinct panels pass. Targeted tests should establish if failure is a standalone formula, interaction, or accumulated state. Record exact formula and successful full-sequence typesetting, then review its visuals before applying. Static frame extraction is separately diagnosed.


## GX-2 evidence and mitigation
13/17 passes. Original rows and 14/2→15/1 pass alone. Full original equation sequence passes serial animations, but all four equivalent formula variants fail in parallel full sequences. Do not change equations. Serial top-level animations are the best evidence-backed mitigation, not a confirmed internal engine fix. Production gate now exercises the full original serial sequence with and without preflight. Actual silent preview is audited before narration. Serial timing is 0.2 s per object in/out plus 0.6 s fully visible; narration uses real audio with increased exit budget. No historical lesson migration.


## GX-3 evidence
All 22 native regressions passed. Full silent lesson rendered 88.40 s and 34 states with serial animations. Gate rejected 20 layout findings (small a/c labels, chart label/line intersections). VQ-029 mitigated for this preview; VQ-031 repair pending verification. Review artifact 15815600179; no claim of human visual review.


## GX-4 result
Native preview and quick regression pass. 17/20 layout warnings eliminated; remaining three all from a single deflection legend. R6 relocates curve labels outside plotting region. Production uses strict preview gate before audio; all published artifacts remain candidates until human review.
