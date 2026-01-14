import ast


class GuardrailViolation(Exception):
    pass


class Guardrail:

    PROHIBITED_NODES = (ast.Import, ast.ImportFrom)

    def static_analysis(self, code: str):
        tree = ast.parse(code)

        for node in ast.walk(tree):
            if isinstance(node, self.PROHIBITED_NODES):
                raise GuardrailViolation("External imports are prohibited")

            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in {"random"}:
                    raise GuardrailViolation("Random operations prohibited")

    def validate_input_schema(self, data):
        if not isinstance(data, list):
            raise GuardrailViolation("Input must be list")

    def validate_output_schema(self, data):
        if not isinstance(data, list):
            raise GuardrailViolation("Output must be list")

        for item in data:
            required = {"ticker", "final_score", "sector", "excluded", "exclusion_reason"}
            if not required.issubset(item.keys()):
                raise GuardrailViolation("Invalid output schema")
