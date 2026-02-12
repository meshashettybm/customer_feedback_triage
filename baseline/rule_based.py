def classify_feedback_baseline(text: str) -> dict:
    text_lower = text.lower()

    # Category
    if any(word in text_lower for word in ["error", "issue", "problem", "not working"]):
        category = "Complaint"
    elif any(word in text_lower for word in ["feature", "add", "improve"]):
        category = "Feature Request"
    elif any(word in text_lower for word in ["thanks", "love", "great"]):
        category = "Praise"
    else:
        category = "Question"

    # Urgency
    if any(word in text_lower for word in ["urgent", "asap", "immediately"]):
        urgency = "High"
    elif category == "Complaint":
        urgency = "Medium"
    else:
        urgency = "Low"

    # Action
    if urgency == "High":
        action = "Escalate"
    elif category == "Praise":
        action = "Ignore"
    else:
        action = "Respond"

    return {
        "category": category,
        "urgency": urgency,
        "action": action,
        "reasoning": "Rule-based keyword matching"
    }
