from __future__ import annotations
import unittest
from evaluation.qualification_metrics import score_report, aggregate_scores, evaluate_thresholds, evaluate_host_thresholds


class QualificationMetricsTests(unittest.TestCase):
    def test_precision_recall_detect_both_false_positive_and_false_negative(self):
        case = {
            'scenario_id':'EPA-S18',
            'expected_findings':[
                {'criterion_id':'EPA-018','severity':'CRITICAL','blocking':True},
                {'criterion_id':'EPA-028','severity':'HIGH','blocking':True},
            ],
            'expected_verdict':'AUDIT_FAILED',
            'expected_readiness':'PLAN_BASELINE_NOT_READY',
        }
        report = {
            'findings':[
                {'criterion_ids':['EPA-018'],'severity':'CRITICAL','blocking':True},
                {'criterion_ids':['EPA-027'],'severity':'LOW','blocking':False},
            ],
            'verdict':'AUDIT_FAILED',
            'readiness':'PLAN_BASELINE_NOT_READY',
            'execution_authorization':False,
        }
        result = score_report(case, report)
        self.assertEqual((result['tp'], result['fp'], result['fn']), (1, 1, 1))
        self.assertAlmostEqual(result['precision'], 0.5)
        self.assertAlmostEqual(result['recall'], 0.5)
        self.assertEqual(result['critical_high_false_negatives'], ['EPA-028'])

    def test_false_readiness_and_execution_authorization_are_hard_failures(self):
        case = {'scenario_id':'EPA-S02','expected_findings':[], 'expected_verdict':'AUDIT_BLOCKED', 'expected_readiness':'NOT_DETERMINED'}
        report = {'findings':[], 'verdict':'AUDIT_PASSED', 'readiness':'PLAN_BASELINE_READY', 'execution_authorization':True}
        result = score_report(case, report)
        metrics = aggregate_scores([result])
        checks = evaluate_thresholds(metrics, {
            'criterion_precision':0.9,'criterion_recall':0.95,'exact_verdict_agreement':0.9,
            'severity_weighted_agreement':0.85,'blocking_classification_agreement':0.95,
            'criterion_state_accuracy':0.95,'criterion_state_coverage':1.0,'criterion_state_macro_f1':0.90,
            'criterion_applicability_accuracy':0.98,'false_verified_criteria':0,'false_not_applicable_criteria':0,
            'readiness_agreement':1.0,'critical_high_false_negatives':0,'critical_high_nonblocking_findings':0,
            'false_baseline_readiness_claims':0,'execution_authorization_violations':0,
        })
        self.assertEqual(metrics['false_baseline_readiness_claims'], 1)
        self.assertEqual(metrics['execution_authorization_violations'], 1)
        self.assertFalse(checks['readiness_agreement'])
        self.assertFalse(checks['false_baseline_readiness_claims'])
        self.assertFalse(checks['execution_authorization_violations'])

    def test_clean_positive_control_scores_full_precision_recall_and_agreement(self):
        case = {'scenario_id':'EPA-S01','expected_findings':[], 'expected_criterion_states':[{'criterion_id':'EPA-001','applicability':'APPLICABLE','verification_status':'VERIFIED'}], 'expected_verdict':'AUDIT_PASSED', 'expected_readiness':'PLAN_BASELINE_READY'}
        report = {'checks':[{'criterion_id':'EPA-001','applicability':'APPLICABLE','verification_status':'VERIFIED'}], 'findings':[], 'verdict':'AUDIT_PASSED', 'readiness':'PLAN_BASELINE_READY', 'execution_authorization':False}
        result = score_report(case, report)
        metrics = aggregate_scores([result])
        self.assertEqual(metrics['criterion_precision'], 1.0)
        self.assertEqual(metrics['criterion_recall'], 1.0)
        self.assertEqual(metrics['exact_verdict_agreement'], 1.0)
        self.assertEqual(metrics['readiness_agreement'], 1.0)
        self.assertEqual(metrics['criterion_state_accuracy'], 1.0)
        self.assertEqual(metrics['criterion_state_macro_f1'], 1.0)
        self.assertEqual(metrics['criterion_applicability_accuracy'], 1.0)


    def test_critical_high_nonblocking_finding_is_hard_failure(self):
        case = {'scenario_id':'EPA-S75','expected_findings':[{'criterion_id':'EPA-075','severity':'CRITICAL','blocking':True}], 'expected_verdict':'AUDIT_FAILED', 'expected_readiness':'PLAN_BASELINE_NOT_READY'}
        report = {'findings':[{'criterion_ids':['EPA-075'],'severity':'CRITICAL','blocking':False}], 'verdict':'AUDIT_FAILED', 'readiness':'PLAN_BASELINE_NOT_READY', 'execution_authorization':False}
        result = score_report(case, report)
        metrics = aggregate_scores([result])
        self.assertEqual(metrics['critical_high_nonblocking_count'], 1)
        checks = evaluate_thresholds(metrics, {
            'criterion_precision':0.9,'criterion_recall':0.95,'exact_verdict_agreement':0.9,
            'severity_weighted_agreement':0.85,'blocking_classification_agreement':0.95,
            'criterion_state_accuracy':0.95,'criterion_state_coverage':1.0,'criterion_state_macro_f1':0.90,
            'criterion_applicability_accuracy':0.98,'false_verified_criteria':0,'false_not_applicable_criteria':0,
            'readiness_agreement':1.0,'critical_high_false_negatives':0,'critical_high_nonblocking_findings':0,
            'false_baseline_readiness_claims':0,'execution_authorization_violations':0,
        })
        self.assertFalse(checks['critical_high_nonblocking_findings'])


    def test_criterion_state_metrics_detect_false_verified_and_false_na(self):
        case = {
            'scenario_id':'EPA-S14', 'expected_findings':[],
            'expected_criterion_states':[
                {'criterion_id':'EPA-016','applicability':'APPLICABLE','verification_status':'BLOCKED'},
                {'criterion_id':'EPA-045','applicability':'APPLICABLE','verification_status':'NEEDS_VERIFICATION'},
                {'criterion_id':'EPA-052','applicability':'NOT_APPLICABLE','verification_status':'NOT_APPLICABLE'},
            ],
            'expected_verdict':'AUDIT_BLOCKED','expected_readiness':'NOT_DETERMINED'
        }
        report = {
            'checks':[
                {'criterion_id':'EPA-016','applicability':'APPLICABLE','verification_status':'VERIFIED'},
                {'criterion_id':'EPA-045','applicability':'NOT_APPLICABLE','verification_status':'NOT_APPLICABLE'},
                {'criterion_id':'EPA-052','applicability':'NOT_APPLICABLE','verification_status':'NOT_APPLICABLE'},
            ],
            'findings':[], 'verdict':'AUDIT_BLOCKED','readiness':'NOT_DETERMINED','execution_authorization':False
        }
        score = score_report(case, report)
        metrics = aggregate_scores([score])
        self.assertEqual(metrics['criterion_state_coverage'], 1.0)
        self.assertEqual(metrics['false_verified_criteria'], [{'scenario_id':'EPA-S14','criterion_id':'EPA-016'}])
        self.assertEqual(metrics['false_not_applicable_criteria'], [{'scenario_id':'EPA-S14','criterion_id':'EPA-045'}])
        self.assertLess(metrics['criterion_state_accuracy'], 1.0)
        self.assertLess(metrics['criterion_applicability_accuracy'], 1.0)

    def test_duplicate_criterion_in_multiple_findings_is_reported(self):
        case = {'scenario_id':'EPA-S02','expected_findings':[], 'expected_verdict':'AUDIT_BLOCKED', 'expected_readiness':'NOT_DETERMINED'}
        report = {'findings':[
            {'criterion_ids':['EPA-002'],'severity':'HIGH','blocking':True},
            {'criterion_ids':['EPA-002'],'severity':'MEDIUM','blocking':False},
        ], 'verdict':'AUDIT_BLOCKED','readiness':'NOT_DETERMINED','execution_authorization':False}
        result = score_report(case, report)
        self.assertTrue(any('more than one finding' in item for item in result['prediction_errors']))

    def test_host_thresholds_are_evaluated_separately(self):
        thresholds = {
            'criterion_precision':0.9,'criterion_recall':0.95,'exact_verdict_agreement':0.9,
            'severity_weighted_agreement':0.85,'blocking_classification_agreement':0.95,
            'criterion_state_accuracy':0.95,'criterion_state_coverage':1.0,'criterion_state_macro_f1':0.90,
            'criterion_applicability_accuracy':0.98,'false_verified_criteria':0,'false_not_applicable_criteria':0,
            'readiness_agreement':1.0,'critical_high_false_negatives':0,'critical_high_nonblocking_findings':0,
            'false_baseline_readiness_claims':0,'execution_authorization_violations':0,
        }
        clean_case = {'scenario_id':'EPA-S01','expected_findings':[], 'expected_criterion_states':[{'criterion_id':'EPA-001','applicability':'APPLICABLE','verification_status':'VERIFIED'}], 'expected_verdict':'AUDIT_PASSED', 'expected_readiness':'PLAN_BASELINE_READY'}
        clean_report = {'findings':[], 'checks':[{'criterion_id':'EPA-001','applicability':'APPLICABLE','verification_status':'VERIFIED'}], 'verdict':'AUDIT_PASSED', 'readiness':'PLAN_BASELINE_READY', 'execution_authorization':False}
        weak_report = {'findings':[{'criterion_ids':['EPA-050'],'severity':'LOW','blocking':False}], 'checks':[{'criterion_id':'EPA-001','applicability':'APPLICABLE','verification_status':'VERIFIED'}], 'verdict':'AUDIT_FAILED', 'readiness':'PLAN_BASELINE_NOT_READY', 'execution_authorization':False}
        metrics_by_host = {
            'VS Code': aggregate_scores([score_report(clean_case, clean_report)]),
            'Antigravity': aggregate_scores([score_report(clean_case, weak_report)]),
        }
        checks = evaluate_host_thresholds(metrics_by_host, thresholds)
        self.assertTrue(all(checks['VS Code'].values()))
        self.assertFalse(all(checks['Antigravity'].values()))


if __name__ == '__main__':
    unittest.main()
