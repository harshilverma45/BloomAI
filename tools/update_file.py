from tools.file_paths import display_path, safe_existing_path


def update_file(file_path: str, content: str) -> str:
    """Overwrite an existing UTF-8 text file in this project or F:\\Blooming."""
    try:
        target_path = safe_existing_path(file_path)

        if not target_path.exists():
            return f"Cannot update file: File not found: {file_path}"

        if not target_path.is_file():
            return f"Cannot update file: Path is not a file: {file_path}"

        target_path.write_text(content, encoding="utf-8")
        return f"Updated file: {display_path(target_path)}"
    except OSError as error:
        return f"Cannot update file: {error}"
    except ValueError as error:
        return f"Cannot update file: {error}"
