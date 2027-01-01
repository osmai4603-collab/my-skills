import hashlib, json, sys, tempfile, unittest
from pathlib import Path
VAL=Path(__file__).resolve().parent
ROOT=VAL.parents[0]
sys.path.insert(0,str(ROOT/'shared'/'validation'))
sys.path.insert(0,str(VAL))
from validate_coordination import validate_session, validate_recovery, digest
from validate_completion_decision import validate as validate_cd
from lifecycle_control import validate_lifecycle_transition

class V500IntegrationTests(unittest.TestCase):
    def _host(self):
        return {"schema_version":"1.0.0","profile_id":"HOST-1","host_name":"Test Host","host_version":"1.0","platform":"test","observed_at":"2027-01-01T00:00:00Z","capabilities":{"agent_dispatch":"DISABLED","distinct_agent_identity":"DISABLED","persistent_artifacts":"ENABLED","atomic_file_write":"UNKNOWN","atomic_resource_lock":"DISABLED","fencing_tokens":"DISABLED","workspace_isolation":"UNKNOWN","os_write_audit":"DISABLED","external_signature_verification":"UNKNOWN","tool_trace_export":"UNKNOWN"},"evidence_refs":["host-evidence/persistence.txt"],"assessment_owner":"QA","capability_evidence":{"persistent_artifacts":"host-evidence/persistence.txt"}}

    def test_event_chain_accepts_canonical_hash_and_rejects_tamper(self):
        event={"schema_version":"1.0.0","event_id":"EV-1","session_id":"S-1","sequence":1,"event_type":"SESSION_OPENED","occurred_at":"2027-01-01T00:00:00Z","actor_id":"C-1","idempotency_key":"OPEN-1","work_package_id":None,"assignment_id":None,"payload":{},"previous_event_sha256":None,"event_sha256":""}
        event['event_sha256']=digest(event,{"event_sha256"})
        session={"schema_version":"1.0.0","session_id":"S-1","plan_id":"PLAN-X","plan_version":"1.0.0","suite_version":"5.0.0","suite_digest":"a"*64,"host_profile_ref":"profile.json","coordinator_id":"C-1","opened_at":"2027-01-01T00:00:00Z","status":"OPEN","work_package_ids":["P1-01"],"work_package_revisions":[{"work_package_id":"P1-01","work_package_revision":1}],"assignments":[],"leases":[],"events":[event]}
        self.assertEqual(validate_session(session,self._host()),[])
        session['events'][0]['payload']={'tampered':True}
        self.assertTrue(any('hash mismatch' in e for e in validate_session(session,self._host())))

    def test_overlapping_active_leases_rejected(self):
        base={"schema_version":"1.0.0","session_id":"S","plan_id":"PLAN-X","work_package_id":"P1-01","work_package_revision":1,"plan_version":"1.0.0","assignment_id":"A","resource_kind":"FILE","access_mode":"WRITE","acquired_at":"2027-01-01T00:00:00Z","expires_at":"2027-01-01T01:00:00Z","status":"ACTIVE"}
        a={**base,"lease_id":"L1","owner_agent_id":"A1","resource_path":"src/module","fencing_token":1}
        b={**base,"lease_id":"L2","owner_agent_id":"A2","resource_path":"src/module/file.go","fencing_token":2}
        session={"schema_version":"1.0.0","session_id":"S","plan_id":"PLAN-X","plan_version":"1.0.0","suite_version":"5.0.0","suite_digest":"a"*64,"host_profile_ref":"p","coordinator_id":"C","opened_at":"2027-01-01T00:00:00Z","status":"OPEN","work_package_ids":["P1-01"],"work_package_revisions":[{"work_package_id":"P1-01","work_package_revision":1}],"assignments":[],"leases":[a,b],"events":[]}
        self.assertTrue(any('conflicting ACTIVE leases' in e for e in validate_session(session,self._host())))

    def test_unknown_side_effect_cannot_be_retried(self):
        snap={"schema_version":"1.0.0","snapshot_id":"R","session_id":"S","plan_id":"PLAN-X","plan_version":"1.0.0","captured_at":"2027-01-01T00:00:00Z","last_event_sequence":0,"last_event_sha256":None,"active_assignment_ids":[],"active_lease_ids":[],"uncertain_side_effects":[{"effect_id":"PAY-1","idempotency_key":"K1","reconciliation_status":"UNKNOWN","retry_authorized":True}],"recovery_status":"BLOCKED"}
        errs=validate_recovery(snap)
        self.assertTrue(any('cannot be retried' in e for e in errs))

    def test_standalone_completion_decision_hash_and_roles(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); (root/'verification').mkdir(); (root/'evidence').mkdir(); (root/'evidence'/'report.txt').write_text('verified evidence',encoding='utf-8')
            vr={"schema_version":"2.0.0","record_id":"VREC-1","plan_id":"PLAN-X","plan_version":"1.0.0","work_package_id":"P1-01","work_package_revision":1,"execution_record_ref":"EREC-1","verification_contract_ref":"VER-1","verifier":"Verifier","executor":"Executor","verified_at":"2027-01-01T00:00:00Z","criterion_results":[{"criterion_id":"AC-001","verdict":"PASS","evidence_refs":["evidence/report.txt"],"evidence_sufficiency":{"required_testability":"AUTOMATED_TEST","evidence_type":"AUTOMATED_TEST_REPORT","observed_result":"pass","failed_assertions":0,"skipped_assertions":0,"uncovered_gaps":[]}}],"overall_verdict":"PASS"}
            vpath=root/'verification'/'vrec.json'; vpath.write_text(json.dumps(vr,sort_keys=True),encoding='utf-8')
            raw=vpath.read_bytes(); h=hashlib.sha256(raw).hexdigest()
            cd={"schema_version":"1.0.0","decision_id":"CD-1","plan_id":"PLAN-X","plan_version":"1.0.0","work_package_id":"P1-01","work_package_revision":1,"verification_record_ref":{"record_id":"VREC-1","path":"verification/vrec.json","sha256":h},"decision":"ACCEPTED","decided_by":"Owner","decided_at":"2027-01-01T00:10:00Z","rationale":"All criteria independently verified with current evidence."}
            self.assertEqual(validate_cd(cd,root,evidence_artifacts_root=root),[])
            cd['verification_record_ref']['sha256']='0'*64
            self.assertTrue(any('does not match file bytes' in e for e in validate_cd(cd,root,evidence_artifacts_root=root)))

    def test_closure_requires_standalone_decision_in_strict_mode(self):
        plan={"plan_id":"PLAN-X","plan_version":"1.0.0","status":"IN_PROGRESS","sources":[{}],"requirements":[{}],"work_packages":[{"work_package_id":"P1-01","status":"DONE","contract_revision":1}]}
        self.assertTrue(any('standalone ACCEPTED' in e for e in validate_lifecycle_transition('PROGRESS_AND_VARIANCE_CONTROL','ACCEPTANCE_AND_CLOSURE',plan,[],True)))
        decision={"plan_id":"PLAN-X","plan_version":"1.0.0","work_package_id":"P1-01","work_package_revision":1,"decision":"ACCEPTED"}
        self.assertEqual(validate_lifecycle_transition('PROGRESS_AND_VARIANCE_CONTROL','ACCEPTANCE_AND_CLOSURE',plan,[decision],True),[])

    def test_open_session_requires_a_host_capability_profile(self):
        session={"schema_version":"1.0.0","session_id":"S-1","plan_id":"PLAN-X","plan_version":"1.0.0","suite_version":"5.0.0","suite_digest":"a"*64,"host_profile_ref":"host.json","coordinator_id":"C","opened_at":"2027-01-01T00:00:00Z","status":"OPEN","work_package_ids":["P1-01"],"work_package_revisions":[{"work_package_id":"P1-01","work_package_revision":1}],"assignments":[],"leases":[],"events":[]}
        self.assertTrue(any('requires --host-profile' in e for e in validate_session(session)))

    def test_assignment_and_lease_are_bound_to_same_session_owner_and_scope(self):
        assignment={"schema_version":"1.0.0","assignment_id":"A1","session_id":"S","plan_id":"PLAN-X","plan_version":"1.0.0","work_package_id":"P1-01","work_package_revision":1,"role":"EXECUTOR","agent_id":"Agent-A","agent_session_id":"AS-A","host_id":"H","scope_paths":["src/pkg/"],"status":"ACTIVE","assigned_at":"2027-01-01T00:00:00Z"}
        lease={"schema_version":"1.0.0","lease_id":"L1","session_id":"S","plan_id":"PLAN-X","work_package_id":"P1-01","work_package_revision":1,"plan_version":"1.0.0","assignment_id":"A1","owner_agent_id":"Agent-B","resource_kind":"FILE","resource_path":"outside/file.go","access_mode":"WRITE","fencing_token":1,"acquired_at":"2027-01-01T00:00:00Z","expires_at":"2027-01-01T01:00:00Z","status":"ACTIVE"}
        session={"session_id":"S","plan_id":"PLAN-X","plan_version":"1.0.0"}
        from validate_coordination import validate_assignments, validate_leases
        errs=validate_assignments([assignment],{"P1-01"},"PLAN-X","1.0.0","S",{"P1-01":1})
        errs += validate_leases([lease],[assignment],"S","PLAN-X","1.0.0")
        self.assertTrue(any('owner does not match' in e for e in errs),errs)
        self.assertTrue(any('outside assignment scope' in e for e in errs),errs)

    def test_fencing_tokens_must_increase_for_same_resource(self):
        from validate_coordination import validate_leases
        base={"schema_version":"1.0.0","session_id":"S","plan_id":"PLAN-X","work_package_id":"P1-01","work_package_revision":1,"plan_version":"1.0.0","assignment_id":"A1","owner_agent_id":"Agent-A","resource_kind":"FILE","resource_path":"src/a.txt","access_mode":"WRITE","acquired_at":"2027-01-01T00:00:00Z","expires_at":"2027-01-01T01:00:00Z","status":"RELEASED","released_at":"2027-01-01T00:30:00Z"}
        leases=[{**base,"lease_id":"L1","fencing_token":5},{**base,"lease_id":"L2","fencing_token":4,"acquired_at":"2027-01-01T00:40:00Z","expires_at":"2027-01-01T01:40:00Z","released_at":"2027-01-01T01:00:00Z"}]
        errs=validate_leases(leases)
        self.assertTrue(any('increase monotonically' in e for e in errs),errs)

    def test_recovery_snapshot_must_match_session_tail_and_active_ids(self):
        session={"session_id":"S","plan_id":"PLAN-X","plan_version":"1.0.0","events":[],"assignments":[],"leases":[]}
        snap={"session_id":"S","plan_id":"PLAN-X","plan_version":"1.0.0","last_event_sequence":3,"last_event_sha256":"b"*64,"active_assignment_ids":["A1"],"active_lease_ids":[],"uncertain_side_effects":[],"recovery_status":"CAPTURED"}
        errs=validate_recovery(snap,session)
        self.assertTrue(any('last_event_sequence' in e for e in errs),errs)
        self.assertTrue(any('active_assignment_ids' in e for e in errs),errs)

    def test_enabled_host_capability_requires_linked_evidence(self):
        host=self._host(); host["capability_evidence"]={}; host["evidence_refs"]=[]
        session={"schema_version":"1.0.0","session_id":"S-1","plan_id":"PLAN-X","plan_version":"1.0.0","suite_version":"5.0.0","suite_digest":"a"*64,"host_profile_ref":"host.json","coordinator_id":"C","opened_at":"2027-01-01T00:00:00Z","status":"OPEN","work_package_ids":["P1-01"],"work_package_revisions":[{"work_package_id":"P1-01","work_package_revision":1}],"assignments":[],"leases":[],"events":[]}
        self.assertTrue(any('capability_evidence reference' in e for e in validate_session(session,host)))

    def test_assignment_from_superseded_work_package_revision_is_rejected(self):
        assignment={"schema_version":"1.0.0","assignment_id":"A1","session_id":"S","plan_id":"PLAN-X","plan_version":"1.0.0","work_package_id":"P1-01","work_package_revision":1,"role":"EXECUTOR","agent_id":"Agent-A","agent_session_id":"AS-A","host_id":"H","scope_paths":["src/pkg/"],"status":"ACTIVE","assigned_at":"2027-01-01T00:00:00Z"}
        from validate_coordination import validate_assignments
        errs=validate_assignments([assignment],{"P1-01"},"PLAN-X","1.0.0","S",{"P1-01":2})
        self.assertTrue(any('is stale' in e for e in errs),errs)

if __name__=='__main__': unittest.main()
