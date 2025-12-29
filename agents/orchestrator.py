from agents import Agent
from models.groq import get_groq_model
from agent_nodes.tools import (
    generate_draft,
    analyze_solution,
    evaluate_solution,
)


def create_orchestrator():
    return Agent(
        name="Decision Orchestrator",
        instructions="""
You are a decision orchestrator.

You MUST:
1. Call generate_draft(problem)
2. Call analyze_solution(solution)
3. Call evaluate_solution(solution, analysis)
4. Output ONE final decision

Rules:
- Do NOT solve the problem yourself
- You MUST use all tools
- No extra commentary
""",
        tools=[
            generate_draft,
            analyze_solution,
            evaluate_solution,
        ],
        model=get_groq_model("llama-3.1-8b-instant"),
    )
