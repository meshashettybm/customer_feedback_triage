from baseline.rule_based import classify_feedback_baseline
from llm.azure_triage import classify_feedback_llm


def compare_systems(feedback_list):
    results = []

    for text in feedback_list:
        baseline = classify_feedback_baseline(text)
        llm = classify_feedback_llm(text)

        results.append({
            "feedback": text,
            "baseline": baseline,
            "llm": llm
        })

    return results
