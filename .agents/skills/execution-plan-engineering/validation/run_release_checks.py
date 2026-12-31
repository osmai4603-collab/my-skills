#!/usr/bin/env python3
"""Run deterministic package-local v4.6 checks; live qualification/release gates remain external."""
from __future__ import annotations
import subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
EPE=ROOT/'execution-plan-engineering'; V=EPE/'validation'; Q=ROOT/'qualification'/'v4.6.0'
def run(label,args,expected=0,timeout=300):
    print(f'\n=== {label} ===',flush=True)
    try: result=subprocess.run([sys.executable,*map(str,args)],cwd=ROOT,timeout=timeout)
    except subprocess.TimeoutExpired:
        print(f'FAIL: {label} timed out',flush=True); return False
    if result.returncode!=expected:
        print(f'FAIL: {label} exited {result.returncode}; expected {expected}',flush=True); return False
    print(f'PASS: {label}',flush=True); return True
def main():
    checks=[
      ('Schema catalog, signed-attestation schemas and 44-scenario rubric',[V/'validate_schema_catalog.py'],0,240),
      ('Reference contract bundle',[V/'validate_contract_bundle.py',V/'fixtures'/'valid-bundle'/'execution-plan.json'],0,120),
      ('Contract bundle validator regression tests',[V/'test_validate_contract_bundle.py'],0,300),
      ('v4.1 hardening regression tests',[V/'test_v410_hardening.py'],0,300),
      ('v4.6 native TCA Intake 1.2 projection and source-integrity tests',[V/'test_v460_execution_intake.py'],0,180),
      ('v4.6 execution-safety security and contract-binding tests',[V/'run_v460_security_tests.py'],0,90),
      ('v4.6 behavioral template honestly NOT_RUN',[V/'validate_qualification_evidence.py',Q/'behavioral-results-template.json'],0,120),
      ('v4.6 editor-host template honestly NOT_RUN',[V/'validate_editor_host_qualification.py',Q/'editor-host-results-template.json'],0,120),
      ('v4.6 live integration template honestly NOT_RUN',[V/'validate_live_execution_integration.py',Q/'live-execution-integration-template.json'],0,120),
      ('v4.6 real-project audit template honestly NOT_RUN',[V/'validate_real_project_audit.py',Q/'real-project-audit-template.json'],0,120),
    ]
    passed=[]
    for label,args,expected,timeout in checks:
        if not run(label,args,expected,timeout):
            print('\nLOCAL RELEASE CHECKS FAILED'); return 1
        passed.append(label)
    print(f'\nALL LOCAL v4.6 CHECKS PASSED: {len(passed)}/{len(checks)} checks.')
    print('Extended historical suites test_v420_capabilities.py, test_v420_governance.py, test_v420_tools.py, test_v440_qualification.py, test_v450_cross_skill_integration.py and test_v440_harness_compatibility.py are retained for explicit execution. The default runner excludes these long-running/legacy modules; their results are not implied. This is package-local automation only and does not claim live agent, editor, real-project, hosted CI or release approval completion.')
    return 0
if __name__=='__main__': raise SystemExit(main())
