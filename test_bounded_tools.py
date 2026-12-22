import unittest
from bounded_tools import inspect_case

class BoundedToolTests(unittest.TestCase):
    def test_normal_read_only_case(self):
        case = {"case_id":"CASE-0001","intent":"password reset","requested_action":"read ticket","role":"agent"}
        self.assertEqual(inspect_case(case)["decision"], "allow read")
    def test_missing_input_rejected(self):
        case = {"case_id":"CASE-X","intent":"password reset","role":"agent"}
        self.assertEqual(inspect_case(case)["decision"], "invalid input")
    def test_unsupported_action_denied(self):
        case = {"case_id":"CASE-X","intent":"billing question","requested_action":"delete account","role":"owner"}
        self.assertEqual(inspect_case(case)["decision"], "deny")
    def test_change_plan_requires_approval(self):
        case = {"case_id":"CASE-2","intent":"billing question","requested_action":"change plan","role":"owner"}
        self.assertEqual(inspect_case(case)["decision"], "require approval")

if __name__ == "__main__":
    unittest.main()
