import json
import re

from agents.executor import run_executor
from agents.orchestrator import run_orchestrator
from agents.planner import run_planner
from agents.validator import run_validator


MAX_RETRIES = 2
VALIDATOR_ENABLED = False


def show_menu() -> str:
    """Show the mode menu and return the user's choice."""
    print("\nSelect Mode:")
    print("1. Auto")
    print("2. Planner")
    print("3. Executor")

    return input("\nEnter choice: ").strip()


def extract_json(text: str) -> dict:
    """Extract a small JSON object from an agent response."""
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        return {}

    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError:
        return {}


def validation_passed(feedback: str) -> bool:
    """Check the validator result using the required status line."""
    return "STATUS: PASSED" in feedback.upper()


def ask_for_request() -> str:
    """Read the user's task from the terminal."""
    return input("\nEnter your request: ").strip()


def run_executor_with_validation(user_request: str, plan: str = "") -> str:
    """Run executor, validate its output, and retry when validation fails."""
    if not VALIDATOR_ENABLED:
        print("\n[Validator] Disabled for now. Skipping validation and retries.")
        executor_output = run_executor(user_request=user_request, plan=plan)

        print("\n--- EXECUTOR OUTPUT ---")
        print(executor_output)
        return executor_output

    validator_feedback = ""
    executor_output = ""

    # First run + 2 retry attempts when the validator fails the output.
    for attempt in range(MAX_RETRIES + 1):
        print(f"\n[Executor] Attempt {attempt + 1}")
        executor_output = run_executor(
            user_request=user_request,
            plan=plan,
            validator_feedback=validator_feedback,
        )

        print("\n--- EXECUTOR OUTPUT ---")
        print(executor_output)

        print("\n[Validator] Reviewing executor output...")
        validator_output = run_validator(
            user_request=user_request,
            plan=plan,
            executor_output=executor_output,
        )

        print("\n--- VALIDATOR OUTPUT ---")
        print(validator_output)

        if validation_passed(validator_output):
            print("\nValidation passed.")
            return executor_output

        validator_feedback = validator_output

        if attempt < MAX_RETRIES:
            print("\nValidation failed. Retrying executor with feedback...")

    print("\nValidation failed after maximum retries.")
    return executor_output


def run_auto_mode() -> None:
    """Run orchestrator, optional planner, executor, and validator."""
    user_request = ask_for_request()
    if not user_request:
        print("Please enter a request.")
        return

    print("\n[Orchestrator] Deciding whether planning is needed...")
    orchestrator_output = run_orchestrator(user_request)
    orchestration = extract_json(orchestrator_output)
    use_planner = orchestration.get("use_planner", True)

    print("\n--- ORCHESTRATOR OUTPUT ---")
    print(orchestrator_output)

    plan = ""
    if use_planner:
        print("\n[Planner] Creating plan...")
        plan = run_planner(user_request)

        print("\n--- PLAN ---")
        print(plan)
    else:
        print("\n[Planner] Skipped by orchestrator.")

    run_executor_with_validation(user_request=user_request, plan=plan)


def run_planner_mode() -> None:
    """Run only the planner agent."""
    user_request = ask_for_request()
    if not user_request:
        print("Please enter a request.")
        return

    print("\n[Planner] Creating plan...")
    plan = run_planner(user_request)

    print("\n--- PLAN ---")
    print(plan)


def run_executor_mode() -> None:
    """Run executor directly, then validate internally."""
    user_request = ask_for_request()
    if not user_request:
        print("Please enter a request.")
        return

    run_executor_with_validation(user_request=user_request)


def main() -> None:
    choice = show_menu()

    if choice == "1":
        run_auto_mode()
    elif choice == "2":
        run_planner_mode()
    elif choice == "3":
        run_executor_mode()
    else:
        print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
