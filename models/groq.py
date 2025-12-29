import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents.models.openai_chatcompletions import OpenAIChatCompletionsModel

# Load environment variables ONCE when this module is imported
load_dotenv()


def get_groq_model(model_name: str) -> OpenAIChatCompletionsModel:
    """
    Returns a Groq-backed OpenAIChatCompletionsModel.
    Uses python-dotenv to load GROQ_API_KEY.
    """
    # api_key = os.getenv("GROQ_API_KEY")
    # print(api_key,"apikey")
    # if not api_key:
    #     raise RuntimeError(
    #         "GROQ_API_KEY is not set. "
    #         "Ensure .env exists and python-dotenv is installed."
    #     )

    client = AsyncOpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key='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'
    )

    return OpenAIChatCompletionsModel(
        model=model_name,
        openai_client=client
    )
