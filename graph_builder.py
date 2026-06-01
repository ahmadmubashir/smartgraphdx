# graph_builder.py
from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from rag.retriever import retrieve_evidence
from agents.explanation_agent import generate_explanation

class AgentState(TypedDict):
    probability: float
    risk_level: str
    risk_factors: List[str]
    evidence: str
    explanation: str                # from Explanation Agent
    risk_advice: str
    lifestyle_advice: str
    monitoring_advice: str
    summary: str

def evidence_agent(state: AgentState) -> AgentState:
    """Retrieve relevant guidelines based on risk profile."""
    query = f"""
    Diabetes risk level: {state['risk_level']}
    Risk factors: {', '.join(state['risk_factors'])}
    Clinical guidelines for diabetes management, lifestyle, monitoring.
    """
    evidence = retrieve_evidence(query)
    state["evidence"] = evidence if evidence else "No specific guidelines retrieved."
    return state

def explanation_agent(state: AgentState) -> AgentState:
    """Generate a human‑readable explanation of why the risk prediction occurred."""
    explanation = generate_explanation(
        probability=state["probability"],
        risk_level=state["risk_level"],
        risk_factors=state["risk_factors"],
        evidence=state["evidence"]
    )
    state["explanation"] = explanation
    return state

def risk_agent(state: AgentState) -> AgentState:
    prob = state["probability"]
    risk = state["risk_level"]
    factors = state["risk_factors"]
    
    if prob > 0.7:
        advice = f"⚠️ High risk ({risk}). Immediate clinical consultation strongly advised."
    elif prob > 0.4:
        advice = f"⚠️ Moderate risk ({risk}). Schedule a check‑up within 3 months."
    else:
        advice = f"✅ Low risk ({risk}). Maintain healthy habits."
    
    if factors:
        advice += f" Key concerns: {', '.join(factors)}."
    
    state["risk_advice"] = advice
    return state

def lifestyle_agent(state: AgentState) -> AgentState:
    factors = state["risk_factors"]
    recommendations = []
    
    if "High BMI" in factors:
        recommendations.append("• Aim for 5–10% weight loss through portion control and daily walking.")
    if "Elevated HbA1c" in factors or "Elevated Blood Glucose" in factors:
        recommendations.append("• Reduce refined carbs and sugars; increase fiber (vegetables, whole grains).")
    if "Hypertension" in factors:
        recommendations.append("• Limit sodium to <2300 mg/day; consider DASH diet.")
    if not recommendations:
        recommendations.append("• Continue balanced diet: lean protein, healthy fats, complex carbohydrates.")
    
    recommendations.append("• Physical activity: 150 min/week moderate exercise (brisk walking, cycling).")
    
    state["lifestyle_advice"] = "\n".join(recommendations)
    return state

def monitoring_agent(state: AgentState) -> AgentState:
    prob = state["probability"]
    if prob > 0.7:
        plan = "• Check fasting glucose weekly.\n• HbA1c every 3 months.\n• Annual eye and foot exams."
    elif prob > 0.4:
        plan = "• Monitor fasting glucose monthly.\n• HbA1c every 6 months.\n• Annual check‑up."
    else:
        plan = "• Annual glucose screening.\n• HbA1c every 1‑2 years if no symptoms."
    
    state["monitoring_advice"] = plan
    return state

def summary_agent(state: AgentState) -> AgentState:
    summary = f"""
### LangGraph Agent Report

**Risk Assessment**  
{state['risk_advice']}

**Why this prediction?**  
{state['explanation']}

**Evidence from Guidelines**  
{state['evidence'][:500]}{'...' if len(state['evidence']) > 500 else ''}

**Lifestyle Recommendations**  
{state['lifestyle_advice']}

**Monitoring Plan**  
{state['monitoring_advice']}
"""
    state["summary"] = summary
    return state

# Build the graph
builder = StateGraph(AgentState)
builder.add_node("evidence_agent", evidence_agent)
builder.add_node("explanation_agent", explanation_agent)
builder.add_node("risk_agent", risk_agent)
builder.add_node("lifestyle_agent", lifestyle_agent)
builder.add_node("monitoring_agent", monitoring_agent)
builder.add_node("summary_agent", summary_agent)

builder.set_entry_point("evidence_agent")
builder.add_edge("evidence_agent", "explanation_agent")
builder.add_edge("explanation_agent", "risk_agent")
builder.add_edge("risk_agent", "lifestyle_agent")
builder.add_edge("lifestyle_agent", "monitoring_agent")
builder.add_edge("monitoring_agent", "summary_agent")
builder.add_edge("summary_agent", END)

graph = builder.compile()