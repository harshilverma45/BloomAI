from langchain.agents import create_agent

from prompts.orchestrator_prompt import ORCHESTRATOR_PROMPT
from utils.model import get_model


orchestrator_agent = create_agent(
    model=get_model(),
    tools=[],
    system_prompt=ORCHESTRATOR_PROMPT,
)


def run_orchestrator(user_request: str) -> str:
    """Decide whether the request should go through the planner."""
    result = orchestrator_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_request,
                }
            ]
        }
    )
    return result["messages"][-1].content
