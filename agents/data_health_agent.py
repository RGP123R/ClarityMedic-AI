import pandas as pd

class DataHealthAgent:
    def __init__(self, df, target_column):
        self.df = df
        self.target = target_column

    def run(self):
        print("DEBUG → target column:", self.target)
        print("DEBUG → dataframe columns:", self.df.columns.tolist())
        diagnosis = {}
        class_counts = self.df[self.target].value_counts()
        majority = class_counts.max()
        minority = class_counts.min()

        ratio = minority / majority
        severity = self._severity_score(ratio)

        diagnosis["issue"] = "Class Imbalance"
        diagnosis["majority_class_count"] = int(majority)
        diagnosis["minority_class_count"] = int(minority)
        diagnosis["imbalance_ratio"] = round(ratio, 3)
        diagnosis["severity_score"] = severity
        diagnosis["risk"] = self._risk_message(severity)
        diagnosis["recommendation"] = self._recommendation(severity)

        return diagnosis

    def _severity_score(self, ratio):
        if ratio < 0.1:
            return 90
        elif ratio < 0.2:
            return 75
        elif ratio < 0.5:
            return 60
        else:
            return 30

    def _risk_message(self, severity):
        if severity >= 80:
            return "Critical risk of biased learning and poor minority recall."
        elif severity >= 60:
            return "High risk of minority class under-representation."
        elif severity >= 40:
            return "Moderate imbalance detected."
        else:
            return "Low imbalance risk."

    def _recommendation(self, severity):
        if severity >= 60:
            return [
                "Use class-weighted loss",
                "Evaluate recall and F1 instead of accuracy",
                "Consider controlled oversampling (SMOTE)"
            ]
        else:
            return ["Monitor class distribution during training"]
