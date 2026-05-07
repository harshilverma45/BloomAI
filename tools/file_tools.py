from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEST_OUTPUT_DIR = PROJECT_ROOT / "test_outputs"
BLOCKED_PATH_PARTS = {".env", ".git", ".venv", "__pycache__"}


def _safe_path(file_path: str, default_to_test_outputs: bool = False) -> Path:
    """Return a project-local path and block paths outside the project."""
    input_path = Path(file_path)

    if default_to_test_outputs and len(input_path.parts) == 1:
        target_path = (TEST_OUTPUT_DIR / input_path).resolve()
    else:
        target_path = (PROJECT_ROOT / input_path).resolve()

    if target_path != PROJECT_ROOT and PROJECT_ROOT not in target_path.parents:
        raise ValueError("File path must stay inside the project folder.")

    relative_parts = set(target_path.relative_to(PROJECT_ROOT).parts)
    if relative_parts & BLOCKED_PATH_PARTS:
        raise ValueError("This path is blocked from file tool access.")

    return target_path


def create_file(file_path: str, content: str) -> str:
    """Create or overwrite a file inside the project folder."""
    try:
        target_path = _safe_path(file_path, default_to_test_outputs=True)
    except ValueError as error:
        return f"Cannot create file: {error}"

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(content, encoding="utf-8")
    return f"Created file: {target_path.relative_to(PROJECT_ROOT)}"


def read_file(file_path: str) -> str:
    """Read a file inside the project folder."""
    try:
        target_path = _safe_path(file_path)
    except ValueError as error:
        return f"Cannot read file: {error}"

    if not target_path.exists():
        return f"File not found: {file_path}"

    if not target_path.is_file():
        return f"Path is not a file: {file_path}"

    return target_path.read_text(encoding="utf-8")


def list_files(directory: str = ".") -> str:
    """List files inside a project folder directory."""
    try:
        target_path = _safe_path(directory)
    except ValueError as error:
        return f"Cannot list files: {error}"

    if not target_path.exists():
        return f"Directory not found: {directory}"

    if not target_path.is_dir():
        return f"Path is not a directory: {directory}"

    files = [
        str(path.relative_to(PROJECT_ROOT))
        for path in sorted(target_path.rglob("*"))
        if path.is_file()
        and not (set(path.relative_to(PROJECT_ROOT).parts) & BLOCKED_PATH_PARTS)
    ]

    if not files:
        return "No files found."

    return "\n".join(files)
