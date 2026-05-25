from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_ROOT = Path("F:/Blooming").resolve()


def _is_inside(path: Path, root: Path) -> bool:
    return path == root or root in path.parents


def _resolve_raw_path(file_path: str, default_root: Path) -> Path:
    if not file_path or not file_path.strip():
        raise ValueError("File path is required.")

    input_path = Path(file_path).expanduser()
    if input_path.is_absolute():
        return input_path.resolve()

    return (default_root / input_path).resolve()


def _normalize_search_text(value: str) -> str:
    return value.lower().replace(" ", "").replace("_", "").replace("-", "")


def _find_output_match(file_path: str) -> Path | None:
    if not OUTPUT_ROOT.exists():
        return None

    query_path = Path(file_path)
    query_name = query_path.name.strip()
    query_stem = query_path.stem.strip()
    query_text = _normalize_search_text(query_stem or query_name)

    matches = []
    for path in OUTPUT_ROOT.rglob("*"):
        if not path.is_file():
            continue

        if path.name.lower() == query_name.lower():
            matches.append(path)
            continue

        path_stem = _normalize_search_text(path.stem)
        if query_text and query_text in path_stem:
            matches.append(path)

    if not matches:
        return None

    matches.sort(key=lambda path: str(path).lower())
    if len(matches) == 1:
        return matches[0]

    choices = ", ".join(display_path(path) for path in matches[:5])
    raise ValueError(f"Multiple matching files found in F:\\Blooming: {choices}")


def safe_project_path(file_path: str) -> Path:
    """Resolve a path inside this project."""
    target_path = _resolve_raw_path(file_path, PROJECT_ROOT)

    if not _is_inside(target_path, PROJECT_ROOT):
        raise ValueError("File path must stay inside the project root.")

    return target_path


def safe_output_path(file_path: str) -> Path:
    """Resolve a path inside the generated output folder."""
    target_path = _resolve_raw_path(file_path, OUTPUT_ROOT)

    if not _is_inside(target_path, OUTPUT_ROOT):
        raise ValueError("File path must stay inside F:\\Blooming.")

    return target_path


def safe_existing_path(file_path: str) -> Path:
    """Resolve an existing path from this project or by searching F:\\Blooming."""
    input_path = Path(file_path).expanduser()

    if input_path.is_absolute():
        target_path = input_path.resolve()
        if _is_inside(target_path, PROJECT_ROOT) or _is_inside(target_path, OUTPUT_ROOT):
            return target_path
        raise ValueError("File path must stay inside the project root or F:\\Blooming.")

    project_path = (PROJECT_ROOT / input_path).resolve()
    output_path = (OUTPUT_ROOT / input_path).resolve()

    if project_path.exists():
        return project_path

    if output_path.exists():
        return output_path

    output_match = _find_output_match(file_path)
    if output_match is not None:
        return output_match

    return project_path


def display_path(path: Path) -> str:
    """Show a stable short path for tool results."""
    if _is_inside(path, PROJECT_ROOT):
        return str(path.relative_to(PROJECT_ROOT))

    if _is_inside(path, OUTPUT_ROOT):
        return f"F:\\Blooming\\{path.relative_to(OUTPUT_ROOT)}"

    return str(path)
