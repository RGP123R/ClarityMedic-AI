from datetime import datetime
import os

def save_report(report_data):
    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report_text = f"""
========================================
🧠 ClarityMedic AI – Persona-Aware Audit Report
========================================

Generated on: {timestamp}

----------------------------------------
📊 DATASET SUMMARY
----------------------------------------
Dataset Path     : {report_data['dataset_path']}
Total Samples    : {report_data['total_samples']}
Positive Cases   : {report_data['positive_cases']}

----------------------------------------
🤖 MODEL INFORMATION
----------------------------------------
Model Path       : {report_data['model_path']}
Target Column    : {report_data['target_column']}

----------------------------------------
🩺 AGENT DECISIONS
----------------------------------------
Explain Model    : {report_data['explain_model']}
Block Training   : {report_data['block_training']}
Severity Level   : {report_data['severity_level']}

----------------------------------------
✅ FINAL STATUS
----------------------------------------
Audit Status     : COMPLETED SUCCESSFULLY

----------------------------------------
📝 INTERPRETATION
----------------------------------------
- Severity Level 0–30  : Low Risk
- Severity Level 31–60 : Moderate Risk
- Severity Level >60   : High Risk

Current Assessment:
→ Severity Level {report_data['severity_level']}: {"Low Risk" if report_data['severity_level'] <= 30 else "Moderate Risk" if report_data['severity_level'] <= 60 else "High Risk"}.

========================================
End of Report
========================================
"""

    with open("reports/clarity_medic_report.txt", "w", encoding="utf-8") as f:
        f.write(report_text)

    print("📝 Report saved at: reports/clarity_medic_report.txt")
