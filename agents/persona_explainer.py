class PersonaExplainer:
    def __init__(self, explanation, severity_score, problem_type="Generic AI Task"):
        self.explanation = explanation
        self.severity = severity_score
        self.problem_type = problem_type

        # Decide explanation mode based on severity
        self.mode = "explainability" if severity_score >= 60 else "governance"

    def explain(self, persona="executive"):
        if self.mode == "governance":
            return self._governance_explanation(persona)
        else:
            return self._explainability_explanation(persona)

    # =====================================================
    # GOVERNANCE MODE (Low / Moderate Risk)
    # =====================================================
    def _governance_explanation(self, persona):
        if persona == "executive":
            return (
                f"The {self.problem_type} model was audited using ClarityMedic AI. "
                f"The severity score is {self.severity}, indicating low to moderate risk. "
                "No critical issues were detected, and the model is suitable for controlled deployment."
            )

        if persona == "ml_engineer":
            return (
                f"For the {self.problem_type} task, the audit did not trigger explainability enforcement. "
                "Dataset quality and model behavior remain within acceptable thresholds. "
                "Routine monitoring is recommended."
            )

        if persona == "compliance":
            return (
                f"The {self.problem_type} system does not currently require compliance escalation. "
                "The severity score remains below governance enforcement thresholds."
            )

        if persona == "end_user":
            return (
                f"This {self.problem_type} system has been reviewed for safety and reliability. "
                "No major issues were identified during evaluation."
            )

        raise ValueError("Unsupported persona")

    # =====================================================
    # EXPLAINABILITY MODE (Elevated / High Risk)
    # =====================================================
    def _explainability_explanation(self, persona):
        if persona == "executive":
            return (
                f"The {self.problem_type} model shows elevated risk (severity score: {self.severity}). "
                "Further review is recommended before full-scale deployment."
            )

        if persona == "ml_engineer":
            factors = "\n".join(
                f"- {factor}"
                for factor in self.explanation["top_contributing_features"]
            )

            return (
                f"SHAP-based local explanation for the {self.problem_type} model indicates "
                "the following dominant contributors:\n"
                f"{factors}\n\n"
                "These features exert the strongest influence on the model’s decision process."
            )

        if persona == "compliance":
            return (
                f"The {self.problem_type} model may introduce bias risks due to dataset imbalance "
                f"(severity score: {self.severity}). "
                "A detailed fairness and impact assessment is recommended before deployment."
            )

        if persona == "end_user":
            return (
                f"Your {self.problem_type} prediction was influenced by multiple factors identified "
                "during the audit. These factors help the system make informed decisions."
            )

        raise ValueError("Unsupported persona")
