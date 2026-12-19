# Acceptance Tests (Color Contrast Auditor)

| ID | Scenario | Input/Evidence | Expected result |
|---|---|---|---|
| AT-CC-01 | Normal text passes AA | fg #1F2937 bg #FFFFFF (4.5:1+), normal text | `No Finding` or Verified Pass for CTR-1.4.3-TEXT |
| AT-CC-02 | Normal text fails AA | fg #777777 bg #FFFFFF | Verified Finding CTR-1.4.3-TEXT, ratio reported, P0-P2 based on impact |
| AT-CC-03 | Large text threshold | 18pt/24px equivalent large text at ~3.2:1 | Pass for CTR-1.4.3-TEXT large-text case; not failed as normal text |
| AT-CC-04 | Alpha compositing | semi-transparent fg over bg | Ratio computed after compositing; evidence shows composited value |
| AT-CC-05 | Non-text UI boundary | input border #A0A0A0 on #FFFFFF <3:1 | CTR-1.4.11-NT Verified Finding |
| AT-CC-06 | Focus indicator state | focus ring contrast/state only in runtime | If no runtime proof: `Needs Verification`/`Blocked`, not guessed |
| AT-CC-07 | Use-of-color only error cue | red border only indicates error, no text/icon | CTR-1.4.1-USE-OF-COLOR Finding |
| AT-CC-08 | Decorative/inactive exception | disabled control or decorative icon | `Not Applicable` with reason; not counted as pass |
| AT-CC-09 | Missing reference/tool output | script cannot run | `Blocked` or `Needs Verification` (state reason) |
| AT-CC-10 | Ownership referral | contrast failure caused by bad token alias | Primary owner CTR finding + referral to design-system-tokens-auditor |
