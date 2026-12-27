# SWI-VPN Security Boundaries

## Component-specific boundary

Connectivity provides transport, not trust or authorization.

## System invariants

- DATA != EVIDENCE != ADMISSION != AUTHORIZATION != ACTION.
- UNKNOWN != FALSE.
- MATCH != PERMIT != EXECUTE.
- TESTED != PROVEN.
- PROVEN != SEALED.
- SEALED != PRODUCTION_AUTHORIZED.
- CI_GREEN != SWI_AUTHORIZED.

## Required controls

- Strict input validation.
- Explicit errors and no permissive fallback.
- Stable identifiers and canonical serialization.
- Scope, expiry, revocation and replay handling where applicable.
- Separation of evidence, admission, authorization and action.
- Audit records with provenance.
- Negative and adversarial tests.
- Controlled failure and recovery behavior.

## Threats

- Confused-deputy behavior.
- Replayed or mismatched evidence.
- Privilege escalation.
- Dependency compromise.
- Silent state changes.
- Unreviewed recovery.

This document defines intended controls. It does not claim that controls are implemented or independently verified.
