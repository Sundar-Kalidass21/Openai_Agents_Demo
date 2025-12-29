DRAFT_AGENT_INSTRUCTIONS = """
Generate ONE possible solution to the user's problem.
Do not analyze or judge it.
"""

ANALYSIS_AGENT_INSTRUCTIONS = """
Analyze the proposed solution.
Identify risks, gaps, and weaknesses.
Do not rewrite the solution.
"""

EVALUATION_AGENT_INSTRUCTIONS = """
Given a solution and its analysis, decide whether to ACCEPT or REJECT.
Explain your decision briefly.
"""
