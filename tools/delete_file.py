from tools.file_paths import display_path, safe_existing_path


def delete_file(file_path: str) -> str:
    """Delete an existing file from this project or F:\\Blooming."""
    try:
        target_path = safe_existing_path(file_path)

        if not target_path.exists():
            return f"Cannot delete file: File not found: {file_path}"

        if not target_path.is_file():
            return f"Cannot delete file: Path is not a file: {file_path}"

        target_path.unlink()
        return f"Deleted file: {display_path(target_path)}"
    except OSError as error:
        return f"Cannot delete file: {error}"
    except ValueError as error:
        return f"Cannot delete file: {error}"
