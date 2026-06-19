# src/escalator.py
import json

def generate_handoff_summary(user_query: str, persona: str, context_chunks: list, escalation_reason: str) -> str:
    """
    Compiles detailed, structured JSON handoff data for an escalating support ticket.
    This fulfills the requirement: "Provide a structured handoff summary during escalation."
    """
    # Extract the sources we attempted to look at (if any)
    attempted_sources = list(set([c["source"] for c in context_chunks])) if context_chunks else ["None found"]
    
    # Calculate the highest confidence score we had before failing
    confidence_score = max([c["score"] for c in context_chunks]) if context_chunks else 0.0

    handoff_data = {
        "status": "ESCALATED_TO_HUMAN",
        "detected_persona": persona,
        "original_issue": user_query,
        "escalation_trigger": escalation_reason,
        "retrieval_confidence_score": round(confidence_score, 2),
        "documents_referenced": attempted_sources,
        "recommended_action": "Review system logs, check specific configurations related to the query, and contact the user directly based on their persona profile."
    }
    
    # Return it as a nicely formatted JSON string
    return json.dumps(handoff_data, indent=4)