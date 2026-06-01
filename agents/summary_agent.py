def summary_agent(state):

    state["summary"] = f"""
Risk Level:
{state['risk_level']}

Lifestyle Advice:
{state['lifestyle']}

Monitoring:
{state['monitoring']}
"""

    return state