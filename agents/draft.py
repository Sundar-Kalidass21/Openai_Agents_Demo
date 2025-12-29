from agents import Agent
from models.groq import get_groq_model
from prompts.instructions import DRAFT_AGENT_INSTRUCTIONS

draft_agent = Agent(
    name="Draft Agent",
    instructions=DRAFT_AGENT_INSTRUCTIONS,
    model=get_groq_model("llama-3.1-8b-instant"),
)
