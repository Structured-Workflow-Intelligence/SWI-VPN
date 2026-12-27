# SWI Component Contract

## Component
SWI-VPN

## Responsibility
Network tunnel and access boundary

## Dependencies
SWI-DEVICE-REGISTRY, SWI-ENCRYPTION

## Kernel and microkernel boundary

This repository consumes versioned SWI governance contracts.
It must not create an independent authority path.

- Kernel: evaluates governance conditions and records decisions.
- Microkernel: validates structural boundaries.
- JOE: human verification and authority.
- ALITA: execution preconditions and integrity safeguards.
- Firefly: alerts only.
- CEK: evidence reconciliation only.
- Commonsense: context and lessons only.

## Required invariants

- DATA != EVIDENCE != ADMISSION != AUTHORIZATION != ACTION
- UNKNOWN != FALSE
- MATCH != PERMIT != EXECUTE
- TESTED != PROVEN
- PROVEN != SEALED
- SEALED != PRODUCTION_AUTHORIZED
- CI_GREEN != SWI_AUTHORIZED

## Integration rules

1. Record upstream repository, version and commit.
2. Reject unknown or incomplete required evidence.
3. Preserve failed and refused records.
4. Do not automatically resume refused or held operations.
5. Do not infer authority from a successful build.
6. Do not copy an upstream implementation without reviewing its contract,
   tests, dependency compatibility and security boundary.
7. Keep production adapters disconnected until separately reviewed.

## Current authority state

PROVEN=NOT_ESTABLISHED
SEALED=NO
PRODUCTION_AUTHORIZED=NO
LIVE_SIM_OPERATION=NOT_AUTHORIZED
