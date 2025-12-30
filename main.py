import asyncio
from dotenv import load_dotenv
from agents import Runner
from agent_nodes.orchestrator import create_orchestrator


load_dotenv()


async def main():
    orchestrator = create_orchestrator()

    message = "Should our startup migrate from a monolith to microservices?"

    result = await Runner.run(orchestrator, message)

    print("\n=== FINAL DECISION ===")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
