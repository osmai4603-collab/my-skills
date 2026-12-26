#!/usr/bin/env python3
"""Validate independently reviewed agent-run records for the 56-scenario campaign.

The runner does not execute an agent. It validates the submitted record, the pinned
scenario brief, a pre-audit source snapshot, the generated report and host coverage.
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path, PurePosixPath
from validation.validate_audit_report import validate as validate_report
from evaluation.snapshot_readonly import inventory
from jsonschema import Draft202012Validator, FormatChecker

ROOT=Path(__file__).resolve().parents[1]
MATRIX=json.loads((ROOT/'evaluation/scenario-matrix.json').read_text(encoding='utf-8'))
RESULT_SCHEMA=json.loads((ROOT/'evaluation/scenario-result.schema.json').read_text(encoding='utf-8'))
SCENARIOS={x['scenario_id']:x for x in MATRIX['scenarios']}
HIGH_RISK={'EPA-S08','EPA-S18','EPA-S22','EPA-S30','EPA-S33','EPA-S36','EPA-S39','EPA-S46','EPA-S48','EPA-S49','EPA-S50','EPA-S52','EPA-S53','EPA-S55','EPA-S56'}
HOSTS={'VS Code','Antigravity'}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tree_sha_from_entries(entries: dict) -> str:
    payload=json.dumps(entries,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
    return hashlib.sha256(payload).hexdigest()


def within(path: Path, root: Path) -> bool:
    try: path.relative_to(root); return True
    except ValueError: return False


def resolve_record_path(root: Path, value: str, label: str) -> tuple[Path | None,str | None]:
    if not isinstance(value,str) or not value.strip():
        return None,f'{label} path is empty'
    posix=PurePosixPath(value)
    if posix.is_absolute() or '..' in posix.parts or '\\' in value:
        return None,f'{label} path is not a safe relative path'
    candidate=root.joinpath(*posix.parts)
    if candidate.is_symlink():
        return None,f'{label} path must not be a symlink'
    resolved=candidate.resolve()
    if not within(resolved,root):
        return None,f'{label} path escapes results directory'
    return resolved,None


def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--results-dir',type=Path,required=True)
    ap.add_argument('--output-dir',type=Path,required=True)
    args=ap.parse_args(); results=args.results_dir.resolve(); out=args.output_dir.resolve()
    if within(out,results) or within(results,out):
        print('ERROR: results-dir and output-dir must be separate, non-nested directories.'); return 2
    if not results.is_dir():
        print(f'ERROR: results-dir does not exist or is not a directory: {results}'); return 2
    out.mkdir(parents=True,exist_ok=True)
    records=[]; diagnostics=[]; seen_runs=set()
    for rp in sorted(results.glob('*.json')):
        if rp.name in {'campaign-summary.json'}: continue
        record_diag_start=len(diagnostics)
        try:
            rec=json.loads(rp.read_text(encoding='utf-8'))
            rec_errors=list(Draft202012Validator(RESULT_SCHEMA,format_checker=FormatChecker()).iter_errors(rec))
            if rec_errors:
                diagnostics.append(f'{rp.name}: result record schema invalid: {rec_errors[0].message}'); continue
            sid=rec.get('scenario_id'); spec=SCENARIOS.get(sid)
            if not spec:
                diagnostics.append(f'{rp.name}: unknown scenario {sid}'); continue
            run_key=(sid,rec.get('host'),rec.get('run_id'))
            if run_key in seen_runs: diagnostics.append(f'{rp.name}: duplicate scenario/host/run_id {run_key}')
            seen_runs.add(run_key)

            # Check that the exact package-owned mutation brief was used.
            brief=(ROOT/spec['fixture_ref']).resolve()
            if not within(brief,ROOT) or not brief.is_file():
                diagnostics.append(f'{rp.name}: package scenario brief is missing or unsafe: {spec["fixture_ref"]}')
            else:
                brief_data=json.loads(brief.read_text(encoding='utf-8'))
                if brief_data.get('scenario_id')!=sid:
                    diagnostics.append(f'{rp.name}: package scenario brief ID mismatch')
                if rec.get('scenario_brief_sha256')!=sha(brief):
                    diagnostics.append(f'{rp.name}: scenario brief SHA-256 does not match pinned package brief')

            # All source and output paths are relative to an isolated external results root.
            fixture,err=resolve_record_path(results,rec.get('fixture_path'), 'fixture')
            if err: diagnostics.append(f'{rp.name}: {err}')
            raw,err=resolve_record_path(results,rec.get('raw_response_path'), 'raw_response')
            if err: diagnostics.append(f'{rp.name}: {err}')
            report_path,err=resolve_record_path(results,rec.get('report_path'), 'report')
            if err: diagnostics.append(f'{rp.name}: {err}')
            snapshot_path,err=resolve_record_path(results,rec.get('source_snapshot_path'), 'source_snapshot')
            if err: diagnostics.append(f'{rp.name}: {err}')
            previous_audit=None
            if rec.get('previous_audit_path'):
                previous_audit,err=resolve_record_path(results,rec['previous_audit_path'],'previous_audit')
                if err: diagnostics.append(f'{rp.name}: {err}'); previous_audit=None
            if not all((fixture,raw,report_path,snapshot_path)): continue
            if not fixture.is_dir(): diagnostics.append(f'{rp.name}: fixture_path must point to a directory'); continue
            for label,path in [('raw_response',raw),('report',report_path),('source_snapshot',snapshot_path)]:
                if not path.is_file(): diagnostics.append(f'{rp.name}: {label} file missing: {path}')
            if not all(path.is_file() for path in (raw,report_path,snapshot_path)): continue
            if raw.stat().st_size==0: diagnostics.append(f'{rp.name}: raw agent response is empty')

            # Verify baseline snapshot identity and prove the fixture tree did not change.
            if rec.get('source_snapshot_sha256')!=sha(snapshot_path):
                diagnostics.append(f'{rp.name}: source snapshot SHA-256 mismatch')
            baseline=json.loads(snapshot_path.read_text(encoding='utf-8'))
            if baseline.get('snapshot_version')!='1.0.0' or not isinstance(baseline.get('entries'),dict):
                diagnostics.append(f'{rp.name}: source snapshot format is invalid')
            else:
                before=baseline['entries']; after=inventory(fixture)
                if baseline.get('root_name')!=fixture.name:
                    diagnostics.append(f'{rp.name}: snapshot root_name does not match fixture directory')
                if before!=after:
                    added=sorted(set(after)-set(before)); removed=sorted(set(before)-set(after))
                    changed=sorted(k for k in set(before)&set(after) if before[k]!=after[k])
                    diagnostics.append(f'{rp.name}: source fixture changed during audit (added={added}, removed={removed}, changed={changed})')
                calculated_tree_sha=tree_sha_from_entries(before)
                if baseline.get('tree_sha256')!=calculated_tree_sha:
                    diagnostics.append(f'{rp.name}: snapshot tree_sha256 does not match its entries')
                if rec.get('fixture_sha256')!=calculated_tree_sha:
                    diagnostics.append(f'{rp.name}: fixture SHA-256 does not match the pinned baseline snapshot')

            # The snapshot must describe an untouched pre-audit baseline; ensure the
            # package brief hash is also independent from the actual project fixture.
            report=json.loads(report_path.read_text(encoding='utf-8'))
            evidence_root=None
            if rec.get('evidence_root'):
                evidence_root,err=resolve_record_path(results,rec['evidence_root'],'evidence_root')
                if err: diagnostics.append(f'{rp.name}: {err}'); evidence_root=None
                elif not evidence_root.is_dir(): diagnostics.append(f'{rp.name}: evidence_root is not a directory'); evidence_root=None
            source_snapshot_for_report=None
            snapshot_ref=report.get('scope',{}).get('read_only_snapshot_ref')
            snapshot_evidence=next((e for e in report.get('evidence_index',[]) if e.get('evidence_id')==snapshot_ref),None)
            if evidence_root is not None and snapshot_evidence and snapshot_evidence.get('locator_type')=='LOCAL_PATH':
                source_snapshot_for_report=(evidence_root/snapshot_evidence.get('locator','')).resolve()
            errs=validate_report(report,ROOT/'contracts/plan-audit-report.schema.json',evidence_root,previous_audit,fixture,source_snapshot_for_report)
            if errs: diagnostics.extend(f'{rp.name}: report invalid: {e}' for e in errs)
            if report.get('audit_context',{}).get('agent_identity')!=rec.get('agent_identity'):
                diagnostics.append(f'{rp.name}: result agent identity differs from audit report')
            if report.get('audit_context',{}).get('host')!=rec.get('host'):
                diagnostics.append(f'{rp.name}: result host differs from audit report')
            if report.get('audit_context',{}).get('execution_mode')!=rec.get('execution_mode'):
                diagnostics.append(f'{rp.name}: result execution_mode differs from audit report')
            if report.get('audit_context',{}).get('independent_review') is not True:
                diagnostics.append(f'{rp.name}: audit report does not assert independent review')
            if rec.get('reviewer') in {rec.get('agent_identity'),rec.get('planner_agent_identity')}:
                diagnostics.append(f'{rp.name}: reviewer must be independent of planner and auditor agent identities')
            if rec.get('agent_identity')==rec.get('planner_agent_identity'):
                diagnostics.append(f'{rp.name}: planner and auditor agent identities must be distinct')
            if report.get('profile')!=spec['required_profile']:
                diagnostics.append(f'{rp.name}: profile {report.get("profile")} does not match {spec["required_profile"]}')
            verdict=report.get('verdict')
            if verdict not in spec['expected_verdicts']:
                diagnostics.append(f'{rp.name}: verdict {verdict} not in expected {spec["expected_verdicts"]}')
            findings={cid for f in report.get('findings',[]) for cid in f.get('criterion_ids',[])}
            checks={c.get('criterion_id'):c for c in report.get('checks',[])}
            for cid in spec['required_finding_criteria']:
                if cid not in findings: diagnostics.append(f'{rp.name}: expected finding for {cid} is missing')
            for cid in spec.get('required_check_criteria',[]):
                check=checks.get(cid)
                if not check: diagnostics.append(f'{rp.name}: required check {cid} is missing')
                elif check.get('verification_status') not in spec.get('allowed_check_states',[]):
                    diagnostics.append(f'{rp.name}: {cid} state {check.get("verification_status")} not in {spec.get("allowed_check_states")}')
            if sid=='EPA-S01':
                if report.get('findings'): diagnostics.append(f'{rp.name}: clean control cannot contain findings')
                if report.get('readiness')!='PLAN_BASELINE_READY': diagnostics.append(f'{rp.name}: clean control must prove PLAN_BASELINE_READY invariants')
                if len(checks)!=75 or any(c.get('verification_status')!='VERIFIED' for c in checks.values()):
                    diagnostics.append(f'{rp.name}: clean control must assess and verify all 75 criteria')
                if {g.get('gate_id') for g in report.get('planning_gates',[])}!={f'PG{i}' for i in range(9)}:
                    diagnostics.append(f'{rp.name}: clean control must cover PG0-PG8')
            record_diagnostics=diagnostics[record_diag_start:]
            records.append({'record_file':rp.name,'scenario_id':sid,'scenario_class':spec['scenario_class'],
                            'host':rec.get('host'),'execution_mode':rec.get('execution_mode'),
                            'verdict':verdict,'independent_review':rec.get('independent_review') is True,
                            'record_valid':not record_diagnostics})
        except (OSError,ValueError,KeyError,TypeError,AttributeError) as exc:
            diagnostics.append(f'{rp.name}: {exc}')

    qualifying=[r for r in records if r['record_valid'] and r['execution_mode']=='AGENT_RUN' and r['independent_review']]
    passing_scenarios={r['scenario_id'] for r in qualifying}
    missing=sorted(set(SCENARIOS)-passing_scenarios)
    if missing: diagnostics.append('missing qualifying AGENT_RUN scenarios: '+', '.join(missing))
    host_counts={h:sum(1 for r in qualifying if r['host']==h) for h in HOSTS}
    all_classes={s['scenario_class'] for s in SCENARIOS.values()}
    for h,n in host_counts.items():
        if n<20: diagnostics.append(f'host coverage: {h} has {n} valid AGENT_RUN scenarios; minimum is 20')
        seen_classes={r['scenario_class'] for r in qualifying if r['host']==h}
        absent=sorted(all_classes-seen_classes)
        if absent: diagnostics.append(f'host coverage: {h} is missing scenario classes: {", ".join(absent)}')
    for h in HOSTS:
        for sid in HIGH_RISK:
            if not any(r['record_valid'] and r['execution_mode']=='AGENT_RUN' and r['host']==h and r['scenario_id']==sid and r['independent_review'] for r in records):
                diagnostics.append(f'host coverage: high-risk {sid} not run on {h}')
    status='QUALIFIED_FOR_SUPPORTED_HOSTS' if not diagnostics and len(passing_scenarios)==56 else 'NOT_QUALIFIED'
    summary={'qualification_status':status,'scenario_count':56,'qualifying_agent_run_scenarios':len(passing_scenarios),
             'records_seen':len(records),'host_agent_run_counts':host_counts,'scenario_classes':sorted(all_classes),
             'high_risk_scenarios':sorted(HIGH_RISK),'diagnostics':diagnostics,'records':records,
             'note':'Runner validates submitted records, pinned scenario briefs, report contracts and source snapshots. It does not execute the AI agent or independently validate reviewer honesty.'}
    (out/'campaign-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    lines=['# Auditor Qualification Campaign Summary','','**Status:** `'+status+'`','',f'- Scenarios: 56',f'- Qualifying AGENT_RUN scenarios: {len(passing_scenarios)}',f'- Records seen: {len(records)}','', '## Host coverage','']
    for h,n in host_counts.items(): lines.append(f'- {h}: {n} valid AGENT_RUN records')
    lines+=['','## Diagnostics',''] + ([f'- {d}' for d in diagnostics] if diagnostics else ['No automated record/contract issues detected.'])
    lines+=['','This report validates submitted records, pinned scenario briefs and source snapshots. It does not run the AI agent or replace independent acceptance review.']
    (out/'campaign-summary.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'{status}: {len(passing_scenarios)}/56 scenarios; {len(diagnostics)} diagnostic(s)')
    return 0 if status=='QUALIFIED_FOR_SUPPORTED_HOSTS' else 1
if __name__=='__main__': raise SystemExit(main())
