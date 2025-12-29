from agents import function_tool, Runner
from agent_nodes.draft import draft_agent
from agent_nodes.analysis import analysis_agent
from agent_nodes.evaluation import evaluation_agent


@function_tool
async def generate_draft(problem: str) -> str:
    """Generate a draft solution"""
    result = await Runner.run(draft_agent, problem)
    return result.final_output


@function_tool
async def analyze_solution(solution: str) -> str:
    """Analyze risks and weaknesses"""
    result = await Runner.run(analysis_agent, solution)
    return result.final_output


@function_tool
async def evaluate_solution(solution: str, analysis: str) -> str:
    """Evaluate and decide ACCEPT or REJECT"""
    message = f"Solution:\n{solution}\n\nAnalysis:\n{analysis}"
    result = await Runner.run(evaluation_agent, message)
    return result.final_output
