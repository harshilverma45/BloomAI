from langchain.agents import create_agent

from prompts.validator_prompt import VALIDATOR_PROMPT
from utils.model import get_model


validator_agent = create_agent(
    model=get_model(),
    tools=[],
    system_prompt=VALIDATOR_PROMPT,
)


def run_validator(user_request: str, plan: str, executor_output: str) -> str:
    """Review the executor output and return a pass/fail status."""
    message = f"""USER REQUEST:
{user_request}

PLAN:
{plan or "No planner output was used."}

EXECUTOR OUTPUT:
{executor_output}
"""

    result = validator_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message,
                }
            ]
        }
    )
    return result["messages"][-1].content
