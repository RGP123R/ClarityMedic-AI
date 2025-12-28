import argparse
import pandas as pd
import joblib
import os

from agents.data_health_agent import DataHealthAgent
from agents.explainability_agent import ExplainabilityAgent
from agents.persona_explainer import PersonaExplainer
from core.core_agent import ClarityCoreAgent
from audit.report_generator import save_report


def load_dataset(path, target_column):
    df = pd.read_csv(path)

    if target_column not in df.columns:
        raise ValueError(f"Target column '{target_column}' not found in dataset")

    X = df.drop(target_column, axis=1)
    y = df[target_column]

    return df, X, y


def run_audit(dataset_path, model_path, target_column, problem_type):
    print("\n🧠 ClarityMedic AI – Model Audit Mode\n")

    os.makedirs("reports", exist_ok=True)

    # 1️⃣ Load dataset
    df, X, y = load_dataset(dataset_path, target_column)
    print(f"✅ Dataset loaded: {dataset_path}")
    print(f"Total samples: {len(df)}")
    print(f"Positive cases: {y.sum()}")

    # 2️⃣ Load trained model
    model = joblib.load(model_path)
    print(f"🤖 Model loaded: {model_path}")

    # 3️⃣ Data Health Diagnosis
    data_health = DataHealthAgent(
        df,
        target_column=target_column
    ).run()
    print("🩺 DataHealthAgent completed")

    # 4️⃣ Core Agent Decision
    core_agent = ClarityCoreAgent(
        data_health_result=data_health,
        config={
            "severity_threshold_explain": 60,
            "severity_threshold_block": 85
        },
        model=model
    )

    decisions = core_agent.decide()

    print("\n🔍 Core Agent Decisions:")
    for k, v in decisions.items():
        print(f"{k}: {v}")

    # 5️⃣ Save STANDARD AUDIT REPORT (always)
    report_data = {
        "dataset_path": dataset_path,
        "model_path": model_path,
        "target_column": target_column,
        "total_samples": len(df),
        "positive_cases": int(y.sum()),
        "explain_model": decisions["explain_model"],
        "block_training": decisions["block_training"],
        "severity_level": decisions["severity_level"]
    }

    save_report(report_data)

    # 6️⃣ Explainability (conditional)
    explanation = None
    if decisions["explain_model"]:
        explain_agent = ExplainabilityAgent(
            model=model,
            X_train=X,
            feature_names=X.columns.tolist()
        )

        instance = X.iloc[[0]]
        explanation = explain_agent.explain_instance(instance)
        print("🧠 ExplainabilityAgent executed")

    # 7️⃣ Persona-Aware Report (always generated)
    persona_agent = PersonaExplainer(
        explanation=explanation,
        severity_score=decisions["severity_level"],
        problem_type=problem_type
    )

    personas = ["executive", "ml_engineer", "compliance", "end_user"]

    with open("reports/persona_report.txt", "w", encoding="utf-8") as f:
        f.write("=== ClarityMedic AI – Persona-Aware Decision Report ===\n\n")
        f.write(f"Problem: {problem_type}\n")
        f.write(f"Severity Score: {decisions['severity_level']}\n")
        f.write(f"Explain Model: {decisions['explain_model']}\n")
        f.write(f"Block Training: {decisions['block_training']}\n\n")

        for persona in personas:
            f.write(f"--- {persona.upper()} EXPLANATION ---\n")
            f.write(persona_agent.explain(persona) + "\n\n")

    print("🧾 Persona-aware report saved to reports/persona_report.txt")

    print("\n🚀 Audit completed successfully.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ClarityMedic AI – Model Audit Tool")

    parser.add_argument("--dataset", required=True, help="Path to dataset CSV")
    parser.add_argument("--model", required=True, help="Path to trained model (.pkl)")
    parser.add_argument("--target", required=True, help="Target column name")
    parser.add_argument("--problem", required=True, help="Problem type")

    args = parser.parse_args()

    run_audit(
        dataset_path=args.dataset,
        model_path=args.model,
        target_column=args.target,
        problem_type=args.problem
    )
