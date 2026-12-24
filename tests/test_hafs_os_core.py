import unittest

from hafs_os_core import Decision, HafsOSCore


class HafsOSCoreTests(unittest.TestCase):
    def setUp(self):
        self.groups = {"source-a": "issuer-a", "source-b": "broker-b", "source-copy": "issuer-a"}
        self.core = HafsOSCore(
            evidence_verifier=lambda source, claim, verifier: (
                verifier == "trusted-reviewer" and claim.startswith("accepted:")
            ),
            source_group_resolver=lambda source: self.groups.get(source),
        )

    def tearDown(self):
        self.core.close()

    def test_missing_permission_asks(self):
        task = self.core.create_task("x", "low", "write", 0)
        self.assertEqual(self.core.decide(task, "agent"), Decision.ASK)

    def test_missing_evidence_verifies(self):
        self.core.grant("agent", "write")
        task = self.core.create_task("x", "medium", "write", 1)
        self.assertEqual(self.core.decide(task, "agent"), Decision.VERIFY)

    def test_low_risk_verified_action_acts(self):
        self.core.grant("agent", "write")
        task = self.core.create_task("x", "low", "write", 1)
        self.core.add_evidence(task, "source-a", "accepted:requirements confirmed", verifier_id="trusted-reviewer")
        self.assertEqual(self.core.decide(task, "agent"), Decision.ACT)

    def test_critical_always_escalates(self):
        self.core.grant("agent", "write")
        task = self.core.create_task("x", "critical", "write", 0)
        self.assertEqual(self.core.decide(task, "agent"), Decision.ESCALATE)

    def test_caller_cannot_set_verified_boolean(self):
        self.core.grant("agent", "write")
        task = self.core.create_task("x", "low", "write", 1)
        with self.assertRaises(TypeError):
            self.core.add_evidence(task, "source-a", "looks good", verified=True)
        self.core.add_evidence(task, "source-a", "looks good")
        self.assertEqual(self.core.decide(task, "agent"), Decision.VERIFY)

    def test_verification_requires_injected_trust_callback(self):
        unconfigured = HafsOSCore()
        try:
            task = unconfigured.create_task("x", "low", "write", 1)
            unconfigured.grant("agent", "write")
            with self.assertRaisesRegex(PermissionError, "no trusted evidence verifier"):
                unconfigured.add_evidence(task, "source-a", "accepted:ok", verifier_id="self-claimed")
        finally:
            unconfigured.close()

    def test_high_risk_requires_two_trusted_source_groups(self):
        self.core.grant("agent", "write")
        task = self.core.create_task("high risk", "high", "write", 1)
        self.core.add_evidence(task, "source-a", "accepted:invoice", verifier_id="trusted-reviewer")
        self.core.add_evidence(task, "source-copy", "accepted:copied invoice", verifier_id="trusted-reviewer")
        self.assertEqual(self.core.decide(task, "agent"), Decision.ESCALATE)
        self.core.add_evidence(task, "source-b", "accepted:independent check", verifier_id="trusted-reviewer")
        self.assertEqual(self.core.decide(task, "agent"), Decision.ACT)

    def test_unregistered_sources_do_not_count_as_independent(self):
        core = HafsOSCore(
            evidence_verifier=lambda source, claim, verifier: True,
        )
        try:
            core.grant("agent", "write")
            task = core.create_task("high risk", "high", "write", 1)
            core.add_evidence(task, "source-a", "accepted", verifier_id="reviewer")
            core.add_evidence(task, "source-b", "accepted", verifier_id="reviewer")
            self.assertEqual(core.decide(task, "agent"), Decision.VERIFY)
        finally:
            core.close()

    def test_verifier_callback_must_return_boolean(self):
        core = HafsOSCore(evidence_verifier=lambda source, claim, verifier: "yes")
        try:
            task = core.create_task("x", "low", "write", 1)
            with self.assertRaisesRegex(TypeError, "return a boolean"):
                core.add_evidence(task, "source-a", "claim", verifier_id="reviewer")
        finally:
            core.close()

    def test_unknown_task_cannot_receive_evidence(self):
        with self.assertRaises(KeyError):
            self.core.add_evidence(999, "source-a", "claim")

    def test_task_and_permission_inputs_are_validated(self):
        with self.assertRaisesRegex(ValueError, "evidence_required"):
            self.core.create_task("x", "low", "write", True)
        with self.assertRaisesRegex(ValueError, "description"):
            self.core.create_task(" ", "low", "write", 1)
        with self.assertRaisesRegex(ValueError, "agent"):
            self.core.grant("", "write")

    def test_verified_evidence_audit_records_verifier_identity(self):
        task = self.core.create_task("x", "low", "write", 1)
        self.core.add_evidence(task, "source-a", "accepted:invoice checked", verifier_id="trusted-reviewer")
        events = self.core.audit(task)
        self.assertTrue(any("verified:by:trusted-reviewer" in event for event in events))


if __name__ == "__main__":
    unittest.main()
