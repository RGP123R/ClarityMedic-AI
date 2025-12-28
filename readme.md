# 🧠 ClarityMedic AI

Agent-Based Responsible AI Auditing System

---

## 📌 Project Overview

ClarityMedic AI is an agent-based system designed to audit machine learning models
and evaluate their reliability, risk, and deployment readiness.

The system works as a **black-box AI auditor**, meaning it does not depend on
how the model was built. Instead, it analyzes:

- The dataset used by the model
- The trained model behavior
- Risk indicators such as imbalance and instability

Based on this analysis, the agent generates **severity-based decisions** and
**stakeholder-specific audit reports**.

---

## 🎯 What Does This Project Do?

ClarityMedic AI answers the question:

**“Is this machine learning model safe and reliable enough to be used?”**

To answer this, the system:

1. Analyzes dataset health
2. Computes a risk severity score
3. Decides whether explainability is required
4. Decides whether the model should be blocked
5. Generates human-readable audit reports

---

## 📥 User Inputs (4 Inputs)

The agent accepts exactly **four inputs from the user**:

| Input         | Description                             |
| ------------- | --------------------------------------- |
| Dataset Path  | Path to the dataset CSV file            |
| Model Path    | Path to the trained model file (`.pkl`) |
| Target Column | Name of the prediction column           |
| Problem Name  | Real-world use case description         |

### Example:

```bash
--dataset data/heart.csv
--model models/heart.pkl
--target target
--problem "Heart Disease Prediction"
```
