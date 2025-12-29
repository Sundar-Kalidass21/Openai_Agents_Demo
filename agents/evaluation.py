"""
Evaluation Agent
Compares options and selects the best one.
"""
from agents import Agent
from models.groq import get_groq_model
from prompts.instructions import EVALUATION_AGENT_INSTRUCTIONS

evaluation_agent = Agent(
    name="Evaluation Agent",
    instructions=EVALUATION_AGENT_INSTRUCTIONS,
    model=get_groq_model("llama-3.1-8b-instant"),
)
