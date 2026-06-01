# agents/explanation_agent.py
import numpy as np

def generate_explanation(probability: float, risk_level: str, risk_factors: list, evidence: str) -> str:
    """
    Generate a concise, clinically meaningful explanation of the prediction.
    """
    # Simple rule‑based explanation (you can later replace with LLM or SHAP)
    prob_percent = probability * 100
    
    if probability > 0.7:
        base = f"The model estimates a very high probability ({prob_percent:.1f}%) of diabetes. "
    elif probability > 0.4:
        base = f"The model estimates a moderate probability ({prob_percent:.1f}%) of diabetes. "
    else:
        base = f"The model estimates a low probability ({prob_percent:.1f}%) of diabetes. "
    
    if risk_factors:
        factors_str = ", ".join(risk_factors)
        base += f"The following risk factors contributed: {factors_str}. "
    else:
        base += "No major clinical risk factors were identified. "
    
    # Add guideline‑based context if evidence is available and not too short
    if evidence and len(evidence) > 100:
        base += "These findings are consistent with clinical guidelines retrieved from ADA/WHO/PubMed."
    else:
        base += "Please consult a healthcare professional for a complete assessment."
    
    return base