class ClarityCoreAgent:
    def __init__(self, data_health_result, config, model=None):
        self.data_health = data_health_result
        self.config = config
        self.model = model

    def decide(self):
        """
        Decide which agents to invoke based on diagnosis.
        """
        decisions = {
            "explain_model": False,
            "block_training": False,
            "severity_level": self.data_health["severity_score"]
        }

        severity = self.data_health["severity_score"]

        if severity >= 60:
            decisions["explain_model"] = True

        if severity >= 85:
            decisions["block_training"] = True

        return decisions
