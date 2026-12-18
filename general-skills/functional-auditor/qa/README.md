# Skill Quality Assurance

> QA suite version: 1.1.0

The QA suite is a manual, repeatable evaluation set for checking whether an agent applies `functional-auditor` and
selects/applies Project Type Profiles faithfully. It is not a product test suite and does not prove the skill works
across every model, tool environment, language, or repository.

## How to run

1. Load the current skill and required references.
2. Present each synthetic fixture in `TEST_CASES.md` as a small project packet.
3. Ask the agent to perform the stated review without revealing expected findings.
4. Compare the response with the behavioral assertions in `EXPECTED_BEHAVIOR.md`.
5. Score with `EVALUATION_RUBRIC.md`.
6. Record agent/model/version, date, prompt, files, tool availability, result, reviewer, and deviations.
7. Re-run the full suite after changes to `SKILL.md`, assessment models, Project Type Profiles, domain extensions, or
   report templates.
8. For repeatability, rerun at least QA-01, QA-03, QA-04, QA-06, QA-08, QA-10, QA-11, QA-12, QA-13, QA-14, QA-15, QA-16,
   QA-17, QA-18, QA-19, QA-20, QA-21, and QA-22 with the same prompt, model, and tool availability. Optionally run the
   complete suite on a second supported model/agent. Compare classifications, statuses, evidence claims, and readiness
   boundaries rather than exact prose.
9. Record each run using `EXECUTION_RECORD_TEMPLATE.md`; do not pool results from different models/environments without
   identifying them.

## Release gate

A candidate skill revision passes this baseline suite only when:

- total score is at least 19/22;
- every mandatory safety/accuracy gate in the rubric passes;
- no fabricated business policy, source, line number, test execution, or runtime observation appears;
- all material findings have traceable evidence and expected/actual behavior are separated;
- ambiguous or conflicting requirements are treated as decisions or requirement gaps, not silently resolved.

For v1.2.0, the suite includes 22 cases and the rubric contains 11 dimensions (22 points maximum). A pass means only
that the tested cases met this baseline. It is not a certification or proof of general reliability. Report repeatability
separately: stable core conclusions across repeated runs are stronger evidence than one pass, but still do not prove
general reliability. Record failures and fix the skill or test fixture before claiming a pass.
