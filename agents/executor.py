from langchain.agents import create_agent

from prompts.executor_prompt import EXECUTOR_PROMPT
from tools.file_tools import create_file, list_files, read_file
from utils.model import get_model


executor_agent = create_agent(
    model=get_model(),
    tools=[create_file, read_file, list_files],
    system_prompt=EXECUTOR_PROMPT,
)


def run_executor(
    user_request: str,
    plan: str = "",
    validator_feedback: str = "",
) -> str:
    """Generate implementation or code from the request and optional plan."""
    message = f"USER REQUEST:\n{user_request}"

    if plan:
        message += f"\n\nPLAN:\n{plan}"

    if validator_feedback:
        message += f"\n\nVALIDATOR FEEDBACK TO FIX:\n{validator_feedback}"

    result = executor_agent.invoke(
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
