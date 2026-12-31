#!/usr/bin/env python3
"""Run v4.6 path-policy and Execution Record security tests in bounded groups."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import test_v460_execution_safety as tests

def run(label, suite):
    print(f"\n=== {label} ===",flush=True)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    return result.wasSuccessful()

def main():
    groups=[
      ("Segment-aware path policy",unittest.defaultTestLoader.loadTestsFromTestCase(tests.PathPolicyTests)),
      ("Execution Record action, output-scope and Git controls",unittest.TestSuite(tests.ExecutionRecordIntegrationTests(n) for n in [
        'test_unrecorded_workspace_change_is_rejected',
        'test_change_must_reference_exact_action_execution',
        'test_output_outside_allow_list_is_rejected'])),
      ("Execution Record signed approval and OS filesystem audit",unittest.TestSuite(tests.ExecutionRecordIntegrationTests(n) for n in [
        'test_complete_signed_execution_record_passes',
        'test_approval_must_authorize_exact_action_id',
        'test_filesystem_write_audit_hash_is_verified',
        'test_filesystem_write_audit_must_match_change_set']))
    ]
    passed=0
    for label,suite in groups:
        if not run(label,suite):
            print("FAIL: v4.6 security test group failed",file=sys.stderr); return 1
        passed+=suite.countTestCases()
    print(f"\nPASS: all {passed}/14 v4.6 security tests passed across bounded groups.")
    return 0
if __name__=='__main__': raise SystemExit(main())
