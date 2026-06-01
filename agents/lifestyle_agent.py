def lifestyle_agent(state):

    risk = state["risk_level"]

    if risk in ["High Risk", "Very High Risk"]:

        state["lifestyle"] = """
• Reduce sugar intake
• Increase exercise
• Weight management
"""

    else:

        state["lifestyle"] = """
• Maintain healthy lifestyle
• Continue regular activity
"""

    return state