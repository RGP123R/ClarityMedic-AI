import shap
import numpy as np
import pandas as pd


class ExplainabilityAgent:
    def __init__(self, model, X_train, feature_names):
        self.model = model
        self.X_train = X_train
        self.feature_names = feature_names

        # SHAP explainer
        self.explainer = shap.Explainer(self.model, self.X_train)

    def explain_instance(self, instance: pd.DataFrame):
        """
        Generate a local explanation for one prediction.
        """
        shap_values = self.explainer(instance)

        explanation = self._interpret_shap_values(
            shap_values.values[0], instance.iloc[0]
        )

        return explanation

    def _interpret_shap_values(self, shap_vals, instance_vals):
        """
        Convert SHAP values into human-readable reasoning.
        """
        contributions = list(zip(self.feature_names, shap_vals))
        contributions.sort(key=lambda x: abs(x[1]), reverse=True)

        top_factors = contributions[:5]

        explanation = {
            "top_contributing_features": [],
            "summary": ""
        }

        for feature, value in top_factors:
            direction = "increased" if value > 0 else "decreased"
            explanation["top_contributing_features"].append(
                f"{feature} {direction} the predicted outcome"
            )

        explanation["summary"] = (
            "The model’s decision was primarily influenced by a small set "
            "of dominant features that significantly shifted the prediction."
        )

        return explanation
