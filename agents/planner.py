from langchain.agents import create_agent

from prompts.planner_prompt import PLANNER_PROMPT
from utils.model import get_model


planner_agent = create_agent(
    model=get_model(),
    tools=[],
    system_prompt=PLANNER_PROMPT,
)


def run_planner(user_request: str) -> str:
    """Create a beginner-friendly implementation plan."""
    result = planner_agent.invoke(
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
