#!/usr/bin/env python3
"""Validate v5.0 coordination sessions, append-only event chains, role separation and recorded resource leases.
This tool verifies artifacts; it does not create host-level locks or dispatch agents.
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any
try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    Draft202012Validator = None
    FormatChecker = None

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = ROOT / "shared" / "orchestration-contracts"

def canonical_bytes(doc: dict[str, Any], omit: set[str] | None = None) -> bytes:
    clean = {k:v for k,v in doc.items() if k not in (omit or set())}
    return json.dumps(clean, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def digest(doc: dict[str, Any], omit: set[str] | None = None) -> str:
    return hashlib.sha256(canonical_bytes(doc, omit)).hexdigest()

def schema_errors(kind: str, doc: dict[str, Any]) -> list[str]:
    if Draft202012Validator is None:
        return ["jsonschema>=4.18,<5 is required"]
    path = SCHEMA_DIR / f"{kind}.schema.json"
    schema = json.loads(path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    v = Draft202012Validator(schema, format_checker=FormatChecker())
    return [f"{kind}: JSON Schema violation at {'.'.join(map(str,e.absolute_path)) or '$'}: {e.message}"
            for e in sorted(v.iter_errors(doc), key=lambda e:(list(map(str,e.absolute_path)),e.message))]

def norm_path(value: str) -> str | None:
    raw = value.replace("\\", "/")
    p = PurePosixPath(raw)
    if p.is_absolute() or not raw or any(x in {"", ".", ".."} for x in raw.split("/")):
        return None
    if raw.startswith("/") or (len(raw) > 1 and raw[1] == ":"):
        return None
    return str(p)

def paths_overlap(a: str, b: str) -> bool:
    pa, pb = PurePosixPath(a), PurePosixPath(b)
    return pa == pb or pa in pb.parents or pb in pa.parents

def validate_event_chain(events: list[dict[str, Any]], session_id: str) -> list[str]:
    errors=[]; previous=None; expected=1; seen_keys=set(); seen_ids=set(); previous_time=None
    for event in events:
        if event.get("session_id") != session_id:
            errors.append(f"event {event.get('event_id')} has mismatched session_id")
        if event.get("sequence") != expected:
            errors.append(f"event sequence must be contiguous; expected {expected}, got {event.get('sequence')}")
        expected += 1
        if event.get("event_id") in seen_ids:
            errors.append(f"duplicate event_id {event.get('event_id')}")
        seen_ids.add(event.get("event_id"))
        idem=(event.get("actor_id"),event.get("idempotency_key"))
        if idem in seen_keys:
            errors.append(f"duplicate idempotency key for actor {idem[0]}: {idem[1]}")
        seen_keys.add(idem)
        if event.get("previous_event_sha256") != previous:
            errors.append(f"event {event.get('event_id')} has broken previous_event_sha256 link")
        actual=digest(event, {"event_sha256"})
        if event.get("event_sha256") != actual:
            errors.append(f"event {event.get('event_id')} hash mismatch")
        try:
            event_time=datetime.fromisoformat(event.get("occurred_at","").replace("Z","+00:00"))
            if previous_time is not None and event_time < previous_time:
                errors.append(f"event {event.get('event_id')} occurred_at moves backwards")
            previous_time=event_time
        except Exception:
            errors.append(f"event {event.get('event_id')} has an invalid occurred_at timestamp")
        previous=event.get("event_sha256")
    return errors

def validate_assignments(assignments: list[dict[str, Any]], wp_ids: set[str], plan_id: str, plan_version: str, session_id: str, wp_revisions: dict[str,int] | None = None) -> list[str]:
    errors=[]; active_by_wp={}; seen_assignment_ids=set()
    for a in assignments:
        aid=a.get("assignment_id")
        if aid in seen_assignment_ids:
            errors.append(f"duplicate assignment_id {aid}")
        seen_assignment_ids.add(aid)
        if a.get("session_id") != session_id:
            errors.append(f"assignment {aid} is bound to a different coordination session")
        if a.get("plan_id") != plan_id or a.get("plan_version") != plan_version:
            errors.append(f"assignment {aid} is bound to a different plan identity")
        wp=a.get("work_package_id")
        if wp not in wp_ids:
            errors.append(f"assignment {aid} references unknown WorkPackage {wp}")
        elif wp_revisions is not None and a.get("work_package_revision") != wp_revisions.get(wp):
            errors.append(f"assignment {aid} is stale: WorkPackage revision does not match the Coordination Session baseline")
        if a.get("status") == "ACTIVE":
            active_by_wp.setdefault(wp,[]).append(a)
        for raw_path in a.get("scope_paths",[]):
            if norm_path(raw_path) is None:
                errors.append(f"assignment {aid} contains unsafe or non-relative scope path {raw_path!r}")
    for wp, active in active_by_wp.items():
        executors=[a for a in active if a.get("role")=="EXECUTOR"]
        if len(executors)>1:
            errors.append(f"WorkPackage {wp} has more than one ACTIVE EXECUTOR assignment")
    required_separation={"PLANNER","EXECUTOR","VERIFIER","ACCEPTANCE_OWNER"}
    for wp in wp_ids:
        by_role={}
        for a in assignments:
            if a.get("work_package_id")==wp and a.get("status") in {"ACTIVE","COMPLETED"}:
                by_role.setdefault(a.get("role"),[]).append(a)
        roles=[r for r in required_separation if by_role.get(r)]
        for i,r1 in enumerate(roles):
            for r2 in roles[i+1:]:
                for a1 in by_role[r1]:
                    for a2 in by_role[r2]:
                        if a1.get("agent_id")==a2.get("agent_id") or a1.get("agent_session_id")==a2.get("agent_session_id"):
                            errors.append(f"role separation violation for {wp}: {r1} and {r2} share an agent identity/session")
    return errors

def _within_scope(resource_path: str, scope_path: str) -> bool:
    resource=norm_path(resource_path); raw_scope=scope_path.replace("\\", "/")
    scope=norm_path(raw_scope.rstrip("/"))
    if resource is None or scope is None:
        return False
    if raw_scope.endswith("/"):
        return resource == scope or scope in PurePosixPath(resource).parents
    return resource == scope

def validate_leases(leases: list[dict[str, Any]], assignments: list[dict[str, Any]] | None = None,
                    session_id: str | None = None, plan_id: str | None = None, plan_version: str | None = None) -> list[str]:
    errors=[]; active=[]; seen_ids=set(); by_resource={}
    assignment_map={a.get("assignment_id"):a for a in (assignments or []) if isinstance(a,dict)}
    for lease in leases:
        lid=lease.get("lease_id")
        if lid in seen_ids:
            errors.append(f"duplicate lease_id {lid}")
        seen_ids.add(lid)
        path=norm_path(lease.get("resource_path",""))
        if lease.get("resource_kind") in {"FILE","DIRECTORY"} and path is None:
            errors.append(f"lease {lid} has unsafe resource_path")
            continue
        if session_id and lease.get("session_id") != session_id:
            errors.append(f"lease {lid} is bound to a different coordination session")
        if plan_id and lease.get("plan_id") != plan_id:
            errors.append(f"lease {lid} is bound to a different plan")
        if plan_version and lease.get("plan_version") != plan_version:
            errors.append(f"lease {lid} is bound to a different plan version")
        assignment=assignment_map.get(lease.get("assignment_id"))
        if assignments is not None:
            if assignment is None:
                errors.append(f"lease {lid} references unknown assignment {lease.get('assignment_id')}")
            else:
                if lease.get("work_package_id") != assignment.get("work_package_id"):
                    errors.append(f"lease {lid} WorkPackage does not match its assignment")
                if lease.get("work_package_revision") != assignment.get("work_package_revision"):
                    errors.append(f"lease {lid} WorkPackage revision does not match its assignment")
                if lease.get("plan_version") != assignment.get("plan_version"):
                    errors.append(f"lease {lid} plan_version does not match its assignment")
                if lease.get("owner_agent_id") != assignment.get("agent_id"):
                    errors.append(f"lease {lid} owner does not match assigned agent")
                if lease.get("session_id") != assignment.get("session_id"):
                    errors.append(f"lease {lid} session does not match its assignment")
                if lease.get("status") == "ACTIVE" and assignment.get("status") != "ACTIVE":
                    errors.append(f"ACTIVE lease {lid} requires an ACTIVE assignment")
                if lease.get("resource_kind") in {"FILE","DIRECTORY"} and not any(
                    _within_scope(lease.get("resource_path",""), scope) for scope in assignment.get("scope_paths",[])
                ):
                    errors.append(f"lease {lid} resource is outside assignment scope_paths")
        token_key=(lease.get("resource_kind"), path if path is not None else lease.get("resource_path"))
        by_resource.setdefault(token_key,[]).append(lease)
        if lease.get("status")=="ACTIVE": active.append((lease,path))
    for resource, items in by_resource.items():
        def time_key(item):
            raw=item.get("acquired_at","")
            try: return datetime.fromisoformat(raw.replace("Z","+00:00"))
            except Exception: return datetime.min.replace(tzinfo=timezone.utc)
        ordered=sorted(items,key=time_key)
        previous_token=0
        for item in ordered:
            token=item.get("fencing_token",0)
            if token <= previous_token:
                errors.append(f"fencing_token must increase monotonically for resource {resource}; got {token} after {previous_token}")
            previous_token=token
        for item in items:
            try:
                acquired=datetime.fromisoformat(item["acquired_at"].replace("Z","+00:00"))
                expires=datetime.fromisoformat(item["expires_at"].replace("Z","+00:00"))
                if expires <= acquired:
                    errors.append(f"lease {item.get('lease_id')} expires_at must be later than acquired_at")
            except Exception:
                pass
    for i,(a,pa) in enumerate(active):
        for b,pb in active[i+1:]:
            same_nonfile=a.get("resource_kind") not in {"FILE","DIRECTORY"} or b.get("resource_kind") not in {"FILE","DIRECTORY"}
            overlap=(a.get("resource_path")==b.get("resource_path")) if same_nonfile else paths_overlap(pa,pb)
            conflict=overlap and (a.get("access_mode") in {"WRITE","EXCLUSIVE"} or b.get("access_mode") in {"WRITE","EXCLUSIVE"})
            if conflict:
                errors.append(f"conflicting ACTIVE leases {a.get('lease_id')} and {b.get('lease_id')} overlap at {a.get('resource_path')} / {b.get('resource_path')}")
    return errors

def validate_recovery(snapshot: dict[str, Any], session: dict[str, Any] | None = None) -> list[str]:
    errors=[]; effect_ids=set(); idempotency_keys=set()
    for item in snapshot.get("uncertain_side_effects",[]):
        effect_id=item.get("effect_id"); idem=item.get("idempotency_key")
        if effect_id in effect_ids: errors.append(f"duplicate uncertain side-effect id {effect_id}")
        if idem in idempotency_keys: errors.append(f"duplicate side-effect idempotency_key {idem}")
        effect_ids.add(effect_id); idempotency_keys.add(idem)
        status=item.get("reconciliation_status")
        if status=="UNKNOWN" and item.get("retry_authorized"):
            errors.append(f"uncertain side effect {effect_id} cannot be retried while status is UNKNOWN")
        if item.get("retry_authorized") and status not in {"RECONCILED_NO_EFFECT","SAFE_TO_RETRY"}:
            errors.append(f"side effect {effect_id} retry requires RECONCILED_NO_EFFECT or SAFE_TO_RETRY")
        if status!="UNKNOWN" and not item.get("reconciled_by"):
            errors.append(f"side effect {effect_id} reconciliation requires reconciled_by")
        if status!="UNKNOWN" and not item.get("reconciliation_evidence_ref"):
            errors.append(f"side effect {effect_id} reconciliation requires evidence")
    if snapshot.get("recovery_status")=="RECONCILED" and any(
        x.get("reconciliation_status")=="UNKNOWN" for x in snapshot.get("uncertain_side_effects",[]) if isinstance(x,dict)
    ):
        errors.append("recovery_status RECONCILED is invalid while an uncertain side effect remains UNKNOWN")
    if session is not None:
        for field in ("session_id","plan_id","plan_version"):
            if snapshot.get(field)!=session.get(field): errors.append(f"Recovery Snapshot {field} does not match Coordination Session")
        events=session.get("events",[])
        last_seq=events[-1].get("sequence",0) if events else 0
        last_hash=events[-1].get("event_sha256") if events else None
        if snapshot.get("last_event_sequence")!=last_seq: errors.append("Recovery Snapshot last_event_sequence does not match Coordination Session")
        if snapshot.get("last_event_sha256")!=last_hash: errors.append("Recovery Snapshot last_event_sha256 does not match Coordination Session")
        active_assignments=sorted(a.get("assignment_id") for a in session.get("assignments",[]) if a.get("status")=="ACTIVE")
        active_leases=sorted(l.get("lease_id") for l in session.get("leases",[]) if l.get("status")=="ACTIVE")
        if sorted(snapshot.get("active_assignment_ids",[]))!=active_assignments: errors.append("Recovery Snapshot active_assignment_ids do not match Coordination Session")
        if sorted(snapshot.get("active_lease_ids",[]))!=active_leases: errors.append("Recovery Snapshot active_lease_ids do not match Coordination Session")
    return errors

def validate_session(session: dict[str, Any], host: dict[str, Any] | None = None) -> list[str]:
    errors=schema_errors("coordination-session",session)
    if errors: return errors
    sid=session["session_id"]
    for a in session.get("assignments",[]): errors += schema_errors("agent-assignment",a)
    for l in session.get("leases",[]): errors += schema_errors("resource-lease",l)
    for e in session.get("events",[]): errors += schema_errors("coordination-event",e)
    errors += validate_event_chain(session.get("events",[]),sid)
    wp_revision_items=session.get("work_package_revisions",[])
    revision_ids=[x.get("work_package_id") for x in wp_revision_items if isinstance(x,dict)]
    if len(revision_ids)!=len(set(revision_ids)):
        errors.append("Coordination Session contains duplicate WorkPackage revision entries")
    wp_revisions={x.get("work_package_id"):x.get("work_package_revision") for x in wp_revision_items if isinstance(x,dict)}
    if set(wp_revisions)!=set(session.get("work_package_ids",[])):
        errors.append("work_package_revisions must cover exactly the session work_package_ids")
    known_actors={session.get("coordinator_id")} | {a.get("agent_id") for a in session.get("assignments",[]) if isinstance(a,dict)}
    assignment_by_id={a.get("assignment_id"):a for a in session.get("assignments",[]) if isinstance(a,dict)}
    for event in session.get("events",[]):
        if event.get("actor_id") not in known_actors:
            errors.append(f"event {event.get('event_id')} actor_id does not resolve to coordinator or an assigned agent")
        if event.get("work_package_id") is not None and event.get("work_package_id") not in set(session.get("work_package_ids",[])):
            errors.append(f"event {event.get('event_id')} references an unknown WorkPackage")
        if event.get("assignment_id") is not None:
            assignment=assignment_by_id.get(event.get("assignment_id"))
            if assignment is None:
                errors.append(f"event {event.get('event_id')} references an unknown assignment")
            elif event.get("work_package_id") not in {None,assignment.get("work_package_id")}:
                errors.append(f"event {event.get('event_id')} WorkPackage does not match its assignment")
    if session.get("status")=="CLOSED":
        if any(a.get("status")=="ACTIVE" for a in session.get("assignments",[]) if isinstance(a,dict)):
            errors.append("CLOSED coordination session cannot retain ACTIVE assignments")
        if any(l.get("status")=="ACTIVE" for l in session.get("leases",[]) if isinstance(l,dict)):
            errors.append("CLOSED coordination session cannot retain ACTIVE resource leases")
    errors += validate_assignments(session.get("assignments",[]),set(session.get("work_package_ids",[])),session["plan_id"],session["plan_version"],sid,wp_revisions)
    errors += validate_leases(session.get("leases",[]),session.get("assignments",[]),sid,session["plan_id"],session["plan_version"])
    if session.get("status")=="OPEN" and host is None:
        errors.append("OPEN coordination session requires --host-profile; persistence and dispatch capabilities must be assessed")
    if host is not None:
        host_errors=schema_errors("host-capability-profile",host)
        errors += host_errors
        if not host_errors:
            caps=host.get("capabilities",{})
            cap_evidence=host.get("capability_evidence",{})
            evidence_refs=set(host.get("evidence_refs",[]))
            for capability, state in caps.items():
                if state=="ENABLED":
                    ref=cap_evidence.get(capability)
                    if not ref:
                        errors.append(f"host capability {capability}=ENABLED requires capability_evidence reference")
                    elif ref not in evidence_refs:
                        errors.append(f"host capability evidence for {capability} must also appear in evidence_refs")
            if session.get("status")=="OPEN" and caps.get("persistent_artifacts")!="ENABLED":
                errors.append("OPEN coordination session requires persistent_artifacts=ENABLED or a documented external durable journal")
            active=[a for a in session.get("assignments",[]) if a.get("status")=="ACTIVE" and a.get("role")=="EXECUTOR"]
            if len(active)>1:
                if caps.get("agent_dispatch")!="ENABLED": errors.append("multiple ACTIVE EXECUTOR assignments require host agent_dispatch=ENABLED")
                if caps.get("distinct_agent_identity")!="ENABLED": errors.append("multiple ACTIVE EXECUTOR assignments require host distinct_agent_identity=ENABLED")
                identities=[(a.get("agent_id"),a.get("agent_session_id")) for a in active]
                if len(set(x[0] for x in identities))!=len(identities) or len(set(x[1] for x in identities))!=len(identities):
                    errors.append("concurrent EXECUTOR assignments require distinct agent_id and agent_session_id values")
                for i,a in enumerate(active):
                    for b in active[i+1:]:
                        overlaps=any(paths_overlap(norm_path(x),norm_path(y)) for x in a.get("scope_paths",[]) for y in b.get("scope_paths",[]) if norm_path(x) and norm_path(y))
                        if overlaps and (caps.get("atomic_resource_lock")!="ENABLED" or caps.get("fencing_tokens")!="ENABLED"):
                            errors.append("overlapping concurrent execution is prohibited without host-enforced atomic locks and fencing tokens")
    return errors

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="cmd",required=True)
    s=sub.add_parser("session"); s.add_argument("session",type=Path); s.add_argument("--host-profile",type=Path)
    r=sub.add_parser("recovery"); r.add_argument("snapshot",type=Path); r.add_argument("--session",type=Path,help="bind snapshot to its Coordination Session")
    args=ap.parse_args()
    if args.cmd=="session":
        doc=json.loads(args.session.read_text(encoding="utf-8")); host=json.loads(args.host_profile.read_text(encoding="utf-8")) if args.host_profile else None
        errors=validate_session(doc,host)
    else:
        doc=json.loads(args.snapshot.read_text(encoding="utf-8"))
        session=json.loads(args.session.read_text(encoding="utf-8")) if args.session else None
        errors=schema_errors("recovery-snapshot",doc)+validate_recovery(doc,session)
    for e in errors: print("ERROR:",e)
    if not errors: print("PASS: coordination artifact validated; host enforcement is only credited when independently evidenced")
    return 1 if errors else 0
if __name__=="__main__": raise SystemExit(main())
