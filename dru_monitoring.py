import json
from collections import Counter

# ==========================================
# Post-Market Drug Monitoring System
# Topic: Monitoring drug side effects after they hit the market
# ==========================================

# Sample data representing reported Adverse Drug Reactions (ADRs)
# In a real project, this data comes from databases like FAERS or EHRs.
mock_data = [
    {"patient_id": 101, "drug": "Paracetamol", "reaction": "Nausea", "severity": "Mild"},
    {"patient_id": 102, "drug": "Ibuprofen", "reaction": "Stomach Bleeding", "severity": "Severe"},
    {"patient_id": 103, "drug": "Paracetamol", "reaction": "Rash", "severity": "Moderate"},
    {"patient_id": 104, "drug": "Amoxicillin", "reaction": "Allergic Reaction", "severity": "Severe"},
    {"patient_id": 105, "drug": "Ibuprofen", "reaction": "Headache", "severity": "Mild"},
    {"patient_id": 106, "drug": "Paracetamol", "reaction": "Nausea", "severity": "Mild"},
]

def analyze_drug_safety(reports):
    """
    Analyzes adverse drug reactions and identifies high-risk drugs.
    """
    print("--- Post-Market Drug Safety Report ---\n")
    total_reports = len(reports)
    print(f"Total Adverse Event Reports Analyzed: {total_reports}\n")

    # 1. Count reactions
    reactions = [report["reaction"] for report in reports]
    reaction_counts = Counter(reactions)
    
    print("Most Common Adverse Reactions:")
    for reaction, count in reaction_counts.most_common(3):
        print(f"- {reaction}: {count} cases")
    
    print("\n-----------------------------\n")

    # 2. Flag Severe Cases (Requires immediate attention)
    print("ALERTS: Severe Cases Requiring FDA/Regulatory Review:")
    severe_cases = [report for report in reports if report["severity"] == "Severe"]
    
    if not severe_cases:
        print("No severe cases detected. Drugs are safe for now.")
    else:
        for case in severe_cases:
            print(f"⚠️ WARNING: Patient {case['patient_id']} had a severe '{case['reaction']}' reaction to {case['drug']}.")

if __name__ == "__main__":
    analyze_drug_safety(mock_data)
