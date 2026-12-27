"""Structural evidence-reference validation.

This module checks input shape only.
It does not authenticate issuers, prove evidence, admit evidence,
grant authority, or execute actions.
"""

from collections.abc import Mapping
import re

COMPONENT_ID = 'vpn'
COMPONENT_TITLE = 'VPN configuration metadata and connection-state boundaries'
RESPONSIBILITY = 'Defines VPN configuration metadata boundaries. It does not create tunnels or change network settings.'

AUTHORITY = "NONE"
PROVEN = "NOT_ESTABLISHED"
SEALED = "NO"
PRODUCTION_AUTHORIZED = "NO"

REQUIRED_FIELDS = (
    "evidence_id",
    "issuer",
    "digest_sha256",
    "observed_at_ms",
)

def component_profile():
    """Return a descriptive profile; this is not an authorization."""
    return {
        "component_id": COMPONENT_ID,
        "title": COMPONENT_TITLE,
        "responsibility": RESPONSIBILITY,
        "authority": AUTHORITY,
        "proven": PROVEN,
        "sealed": SEALED,
        "production_authorized": PRODUCTION_AUTHORIZED,
    }

def validate_evidence_reference(reference):
    """Return structural error codes for an evidence reference.

    An empty tuple means only that the supplied fields have valid shape.
    It does not mean that the evidence is genuine or trusted.
    """
    if not isinstance(reference, Mapping):
        return ("ERR_REFERENCE_NOT_A_MAPPING",)

    errors = []

    for field in REQUIRED_FIELDS:
        value = reference.get(field)
        if value is None or value == "":
            errors.append("ERR_MISSING_" + field.upper())

    digest = reference.get("digest_sha256")
    if digest not in (None, ""):
        if not isinstance(digest, str) or not re.fullmatch(
            r"[0-9a-fA-F]{64}", digest
        ):
            errors.append("ERR_INVALID_SHA256")

    observed = reference.get("observed_at_ms")
    if observed not in (None, ""):
        if isinstance(observed, bool) or not isinstance(observed, int) or observed <= 0:
            errors.append("ERR_INVALID_OBSERVED_AT")

    issuer = reference.get("issuer")
    if issuer not in (None, "") and not isinstance(issuer, str):
        errors.append("ERR_INVALID_ISSUER_TYPE")

    evidence_id = reference.get("evidence_id")
    if evidence_id not in (None, "") and not isinstance(evidence_id, str):
        errors.append("ERR_INVALID_EVIDENCE_ID_TYPE")

    return tuple(errors)
