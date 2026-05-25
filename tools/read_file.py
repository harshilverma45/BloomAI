from tools.file_paths import safe_existing_path


def read_file(file_path: str) -> str:
    """Read any UTF-8 text file from this project or F:\\Blooming."""
    try:
        target_path = safe_existing_path(file_path)

        if not target_path.exists():
            return f"Cannot read file: File not found: {file_path}"

        if not target_path.is_file():
            return f"Cannot read file: Path is not a file: {file_path}"

        return target_path.read_text(encoding="utf-8")
    except OSError as error:
        return f"Cannot read file: {error}"
    except ValueError as error:
        return f"Cannot read file: {error}"
