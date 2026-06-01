def monitoring_agent(state):

    risk = state["risk_level"]

    if risk in ["High Risk", "Very High Risk"]:

        state["monitoring"] = """
Monitor glucose monthly
Check HbA1c every 3 months
"""

    else:

        state["monitoring"] = """
Annual diabetes screening
"""

    return state