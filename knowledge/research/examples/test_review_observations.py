# Research illustration only. No policy or threshold has been adopted.
"""Synthetic observations for the passive review example."""

import unittest

from review_observations import evaluate


class ObservationTests(unittest.TestCase):
    def setUp(self):
        head = "a" * 40
        self.first = dict(
            repo="example/project", pr=1, writer="agent-a", head=head,
            observed_at="2026-01-01T00:00:00Z", checks_version="run-1",
            primary_event="report-1", blocker_version="v1", blocking=0, batches=1,
            primary_head=head, checks_head=head, required_green=True,
            primary_passed=True, failure_matrix_passed=True,
            dispositions_complete=True, required_humans_clear=True,
        )
        self.last = dict(self.first, observed_at="2026-01-01T00:01:00Z")

    def check(self, expected, **changes):
        result = evaluate([self.first, dict(self.last, **changes)])
        self.assertEqual(result.split()[0], expected)

    def test_advisory_events_do_not_restart_the_clock(self):
        self.check("STABLE", advisory="rate limited")
        self.check("STABLE", advisory="late reply")

    def test_reset_events(self):
        for key in ("primary_event", "checks_version", "blocker_version"):
            with self.subTest(key=key):
                self.check("WAIT", **{key: "new"})
        self.check("WAIT", head="b" * 40)
        self.check("WAIT", observed_at="2026-01-01T00:00:59Z")

    def test_invalid_evidence(self):
        self.check("HOLD", primary_head="b" * 40)
        self.check("HOLD", checks_head="b" * 40)
        self.check("HOLD", required_green="true")
        self.check("HOLD", required_humans_clear=False)
        self.check("HOLD", dispositions_complete=False)
        self.check("HOLD", failure_matrix_passed=False)
        self.check("HOLD", primary_passed=False)
        self.check("HOLD", batches=3)
        self.assertTrue(evaluate([{}]).startswith("HOLD"))
        del self.first["checks_version"]
        self.check("HOLD")

    def test_owner_and_budget(self):
        self.check("STOP", writer="agent-b")
        self.check("STOP", pr=2)
        self.check("HOLD", blocking=1)
        self.check("BLOCKED", blocking=1, batches=2)


if __name__ == "__main__":
    unittest.main()
