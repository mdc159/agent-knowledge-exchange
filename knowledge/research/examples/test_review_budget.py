# Research illustration only. No policy or threshold has been adopted.
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from review_budget import claim


class BudgetTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.db = Path(temp.name) / "pilot.sqlite"

    def reserve(self, **changes):
        fields = dict(pr="example/project#1", base="b", head="h", scope="correctness",
                      provider="copilot", account="plan-a", owner="agent-a")
        return claim(self.db, **{**fields, **changes})

    def test_duplicate_deliveries(self):
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda _: self.reserve(), range(16)))
        self.assertEqual(results.count("RESERVED"), 1)

    def test_existing_review_counts_even_after_push(self):
        self.assertIn("allowance", self.reserve(existing_copilot=True))
        self.assertIn("allowance", self.reserve(head="h2", account="plan-b"))

    def test_lost_response(self):
        self.reserve()  # Simulate losing the result before acknowledgement.
        self.assertIn("reconcile", self.reserve(provider="other"))
        self.assertIn("allowance", self.reserve(scope="recovery", provider="Copilot"))
        self.assertIn("owner", self.reserve(owner="agent-b"))

    def test_distinct_scopes_and_repositories(self):
        self.assertEqual(self.reserve(), "RESERVED")
        self.assertEqual(self.reserve(scope="recovery", provider="other"), "RESERVED")
        self.assertEqual(self.reserve(pr="example/other#1"), "RESERVED")


if __name__ == "__main__":
    unittest.main()
