import json
from evaluation.compare import compare_systems

with open("data/sample_feedback.json") as f:
    feedback_data = json.load(f)

results = compare_systems(feedback_data)

with open("data/results.json", "w") as f:
    json.dump(results, f, indent=2)

print("Triage completed. Results saved to data/results.json")
