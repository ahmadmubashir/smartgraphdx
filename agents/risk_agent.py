def risk_agent(state):

    probability = state["probability"]

    if probability < 0.20:
        state["risk_level"] = "Very Low Risk"

    elif probability < 0.40:
        state["risk_level"] = "Low Risk"

    elif probability < 0.60:
        state["risk_level"] = "Moderate Risk"

    elif probability < 0.80:
        state["risk_level"] = "High Risk"

    else:
        state["risk_level"] = "Very High Risk"

    return state