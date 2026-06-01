from rag.retriever import retrieve_evidence

def evidence_agent(state):

    query = f"""
    Diabetes Risk Level: {state['risk_level']}

    Risk Factors:
    {', '.join(state['risk_factors'])}
    """

    evidence = retrieve_evidence(query)

    state["evidence"] = evidence

    return state