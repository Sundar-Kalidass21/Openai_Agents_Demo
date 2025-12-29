from agents import Agent, Runner
from models.groq import get_groq_model

# Get Groq-backed model
groq_model = get_groq_model("llama-3.1-8b-instant")

# Orchestrator Agent
orchestrator = Agent(
    name="Decision Orchestrator",
    instructions=(
        "You are a decision-making orchestrator agent. "
        "Confirm you are running on a Groq-hosted LLM and explain your role."
    ),
    model=groq_model
)

if __name__ == "__main__":
    result = Runner.run_sync(orchestrator, "Hello")
    print("\n=== AGENT OUTPUT ===")
    print(result.final_output)
