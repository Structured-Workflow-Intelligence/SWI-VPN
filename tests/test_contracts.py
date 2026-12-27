"""Tests for the vpn reference contract."""

import unittest

from swi_component import (
    AUTHORITY,
    PRODUCTION_AUTHORIZED,
    component_profile,
    validate_evidence_reference,
)

class ContractTests(unittest.TestCase):

    def valid_reference(self):
        return {
            "evidence_id": "evidence-001",
            "issuer": "example-issuer",
            "digest_sha256": "a" * 64,
            "observed_at_ms": 1760000000000,
        }

    def test_valid_shape_has_no_structural_errors(self):
        self.assertEqual(validate_evidence_reference(self.valid_reference()), ())

    def test_non_mapping_is_rejected(self):
        self.assertIn(
            "ERR_REFERENCE_NOT_A_MAPPING",
            validate_evidence_reference(None),
        )

    def test_invalid_digest_is_rejected(self):
        reference = self.valid_reference()
        reference["digest_sha256"] = "not-a-hash"
        self.assertIn(
            "ERR_INVALID_SHA256",
            validate_evidence_reference(reference),
        )

    def test_non_positive_timestamp_is_rejected(self):
        reference = self.valid_reference()
        reference["observed_at_ms"] = 0
        self.assertIn(
            "ERR_INVALID_OBSERVED_AT",
            validate_evidence_reference(reference),
        )

    def test_boolean_timestamp_is_rejected(self):
        reference = self.valid_reference()
        reference["observed_at_ms"] = True
        self.assertIn(
            "ERR_INVALID_OBSERVED_AT",
            validate_evidence_reference(reference),
        )

    def test_missing_fields_are_reported(self):
        errors = validate_evidence_reference({"evidence_id": "only-one"})
        self.assertIn("ERR_MISSING_ISSUER", errors)
        self.assertIn("ERR_MISSING_DIGEST_SHA256", errors)

    def test_component_has_no_authority(self):
        profile = component_profile()
        self.assertEqual(AUTHORITY, "NONE")
        self.assertEqual(profile["authority"], "NONE")
        self.assertEqual(PRODUCTION_AUTHORIZED, "NO")
        self.assertEqual(profile["production_authorized"], "NO")

if __name__ == "__main__":
    unittest.main()
