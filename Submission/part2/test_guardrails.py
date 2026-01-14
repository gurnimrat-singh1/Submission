import unittest
from part2.guardrails import Guardrail, GuardrailViolation


class TestGuardrails(unittest.TestCase):

    def setUp(self):
        self.guardrail = Guardrail()

    def test_static_analysis_blocks_import(self):
        code = "import os"
        with self.assertRaises(GuardrailViolation):
            self.guardrail.static_analysis(code)

    def test_output_schema_validation(self):
        bad_output = [{"ticker": "A"}]
        with self.assertRaises(GuardrailViolation):
            self.guardrail.validate_output_schema(bad_output)


if __name__ == "__main__":
    unittest.main()
