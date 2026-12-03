import unittest
from src.infra_audit import audit_environment


class TestInfraAudit(unittest.TestCase):
    def test_audit_returns_expected_keys(self) -> None:
        report = audit_environment()
        self.assertIn("hostname", report)
        self.assertGreaterEqual(report["cpu_count"], 1)


if __name__ == "__main__":
    unittest.main()
