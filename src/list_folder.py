from pathlib import Path

def list_folder(path: str) -> str:    

    p = Path(path).expanduser().resolve()

    if not p.exists():
        return f"Error: '{path}' does not exist."
    if not p.is_dir():
        return f"Error: '{path}' is not a folder."

    files = sorted(p.iterdir(), key=lambda x: x.name.lower())
    if not files:
        return f"'{path}' is empty."
    lines = [f"{f.name}/" if f.is_dir() else f.name for f in files]
    return "\n".join(lines)