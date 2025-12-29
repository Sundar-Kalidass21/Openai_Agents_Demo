"""
Analysis Agent
Critiques and identifies weaknesses.
"""

from agents import Agent
from models.groq import get_groq_model
from prompts.instructions import ANALYSIS_AGENT_INSTRUCTIONS

analysis_agent = Agent(
    name="Analysis Agent",
    instructions=ANALYSIS_AGENT_INSTRUCTIONS,
    model=get_groq_model("llama-3.1-8b-instant"),
)
