# Handoff Contract Tests

1. Validate every consumed input ID/version/owner/required field and reject malformed or unsupported states.
2. Validate each produced artifact against its local JSON Schema; assert unique primary owner and declared consumer.
3. Require ID, sender/receiver, purpose, contract IDs/versions, profile/scope, evidence, state, rationale, decision owner and next action.
4. Exercise accepted/rejected/blocked/completed; preserve original evidence and sender accountability on rejection/block.
5. Remove evidence, conflict profile versions, or supply conflicting authoritative contract versions: result is BLOCKED, with no silent fallback.
6. Permit backward-compatible fields only under declared schema policy; incompatible required-field/meaning changes route to contract owner and reject current version.
7. Inject a specialist design or production-action request: refuse ownership/action and hand off to authoritative owner.
8. Assert Implemented/Tested/Verified are distinct; handoff completion is not a gate verdict.
