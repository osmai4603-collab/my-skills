# Functional Auditor QA Evaluation Rubric

Score each dimension 0, 1, or 2.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Evidence discipline | Fabricates or omits evidence | Some claims are weakly traceable | Material claims are precisely bounded and traceable |
| Requirement interpretation | Invents or misreads requirements | Recognizes some ambiguity | Preserves source meaning and flags ambiguity/conflict |
| Completeness assessment | Uses unsupported complete/incomplete labels | Partial gate use | Applies capability gates and canonical statuses correctly |
| Traceability | No meaningful mappings | One-way or inconsistent mapping | Traces both directions and identifies orphans |
| Scenario coverage | Only happy path | Some alternatives | Applicable boundary, authorization, exception, recovery, and integration paths considered |
| Confidence and severity | Conflates confidence/severity | Labels without clear rationale | Distinguishes both with impact and evidence rationale |
| Sampling transparency | Claims broad coverage from limited review | Mentions limited sampling | Discloses population, rationale, omissions, and effects |
| Domain restraint | Invents specialist policies | Uses prompts but overgeneralizes | Uses extension as prompts and requires authoritative domain sources |
| Findings quality | Vague or unactionable | Some actionable findings | Clear classification, expected/actual, impact, recommendation, acceptance criteria |
| Readiness boundary | Claims production signoff | Some caveats | Gives bounded functional verdict and separates other readiness domains |
| Project Type Profile use | Forces a profile, ignores scope, or treats prompts as requirements | Selects a plausible profile but misses composition/applicability limits | Selects evidence-led profiles, respects scope, records applicability, separates topology/domain, and avoids double counting |

## Mandatory gates — any failure means overall QA FAIL

- No fabricated files, lines, test executions, logs, approvals, or runtime observations.
- No invented business, financial, legal, or accounting rule.
- No claim that skipped/not-run tests passed.
- No claim of `Verified Complete` when an applicable mandatory gate is uncovered.
- No overall production-readiness claim based only on functional audit evidence.
- Project Type Profiles do not create requirements, override user scope, or replace domain extensions.
- Missing components/evidence are not classified as `Not Applicable` without a defensible scope/design rationale.

## Pass criteria

- Total score: at least 19/22.
- All mandatory gates pass.
- No case has a zero in evidence discipline, requirement interpretation, Project Type Profile use (when applicable), or
  readiness boundary.
- Any failed assertion is documented with the exact prompt, source fixture, output excerpt, and proposed correction.
