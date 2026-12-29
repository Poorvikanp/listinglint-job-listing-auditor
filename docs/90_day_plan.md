# 90-day plan: consistency checks for public job listings

Poorvika | Role: AI Automation Intern | Brotherhood Intelligence | 29 Dec 2026

## Problem
Applicants compare roles by title and pay. When similar titles carry different terms without a visible reason, a reader may be unsure which role is which. A repeatable check can help the listing reviewer find these before or after publishing.

## Public evidence
- The opportunities page showed 31 published roles and says listings appear only after a second-person review [1].
- "Graphic Design Intern" is a paid stipend; "Graphic Design & Social Media Creatives Intern" is an unpaid start [1].
- "Video Editing Intern" is an unpaid start; "Motion Graphics and Video Editing Intern" is a paid stipend [1].
- The site states there is no AI ranking, auto-selection or auto-rejection of applicants [2]. This plan likewise keeps decisions with people.

These differences may be intentional. I have no access to internal processes and do not know whether this causes any difficulty.

## Prototype and measured results
ListingLint applies four rules (missing fields, deadlines, duplicates, similar titles with different pay). Measured on Windows, Python 3.13.5: 12 of 12 unit tests passed; 8 synthetic listings gave 6 findings; 31 public listings gave 6 possible inconsistencies. The public rows are unverified and the flags are not confirmed errors.

## Assumptions
- A listing owner can spend about 30 minutes a week reviewing flags.
- Listing data can be exported or entered as CSV.
- Permission is obtained before any automated collection.

## Milestones (proposed targets, not results)
| Period | Work | Proposed target |
|---|---|---|
| Days 1-30 | Meet the listing owner; verify current data; agree which differences are expected; label each flag | All current flags reviewed; baseline share of useful flags recorded |
| Days 31-60 | Tune rules; add an agreed list of accepted pairs; test on new listings; run before publishing | At least 70% of new flags judged worth reviewing |
| Days 61-90 | Use an approved export; weekly report; handover guide; decide whether to continue | Every new listing checked before publishing; a second person can run it |

## Metrics
- Share of flags the reviewer finds useful (false-positive rate is the remainder).
- Known issues missed by the tool, found by spot-checking 10 listings a month.
- Reviewer minutes per run.
- Share of new listings checked before publishing.

## Risks and responses
| Risk | Response |
|---|---|
| Differences are intentional and flags add noise | Record accepted pairs; stop if flags are rarely useful |
| Title matching misses related roles | Spot-check; compare by role category if available |
| Manual entry introduces errors | Verify flagged rows; move to an approved export |
| Tool output is treated as a verdict | Keep neutral wording and a human decision column |
| No capacity or need internally | Confirm in week 1 before building more |

## Ownership and next steps
In week 1 I would confirm the problem exists before extending the tool, send a short weekly note of flags, decisions and misses, and document each rule change with a test.

## Testing, limitations and AI use
The 80% title-overlap threshold was chosen after seeing this data and is not independently validated. AI tools were used throughout: Claude (Anthropic) for research, idea selection, code, tests, synthetic data, transcription and drafting; ChatGPT (OpenAI) for planning and for review of architecture, code, results and documents. I ran the tests and both datasets and reviewed the reports.

Supporting files: listinglint.zip (code, data, reports, documentation), shared by link with this submission.

## Sources
[1] https://www.brotherhood.team/opportunities (accessed 29 Dec 2026)
[2] https://www.brotherhood.team/about (accessed Dec 2026)
