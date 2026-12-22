# Proposed API outline (not an OpenAPI document)

`POST /v1/handover-notes`

- Input: non-empty `summary` and one or more `next_actions`.
- Team identity: derived from authenticated request context; it is not caller-selected.
- Success: `201` with an opaque `note_id`.
- Denial: `403` for a caller without access; no note is created.

This is descriptive fixture content only. It is not a normative or validated OpenAPI
document, generated client, security review, or runtime endpoint.
