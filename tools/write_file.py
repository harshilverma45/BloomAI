from tools.file_paths import display_path, safe_output_path


def write_file(file_path: str, content: str) -> str:
    """Create or overwrite any UTF-8 text file inside F:\\Blooming."""
    try:
        target_path = safe_output_path(file_path)
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(content, encoding="utf-8")
        return f"Wrote file: {display_path(target_path)}"
    except OSError as error:
        return f"Cannot write file: {error}"
    except ValueError as error:
        return f"Cannot write file: {error}"
