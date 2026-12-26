import io
import json
from pathlib import Path

def _read_text(p) -> str:
    return p.read_text(encoding="utf-8")

def _read_json(p) -> str:
    data = json.loads(p.read_text(encoding="utf-8"))
    return json.dumps(data, indent=2)

READERS = {
    '.json': _read_json,
    '.txt': _read_text,
    '.md': _read_text,
    '.py': _read_text,
}

MAX_BYTES = 200_000

def read_file(path: str) -> str:

    p = Path(path).expanduser().resolve()

    if not p.is_file():
        return f"Error: '{path}' does not exist or is not a file."

    if p.stat().st_size > MAX_BYTES:
        return f"Error: '{path}' is too large to read (max {MAX_BYTES} bytes)."

    reader = READERS.get(p.suffix.lower())
    if reader is None:
        return f"Error: unsupported file type '{p.suffix}'."

    try:
        return reader(p)
    except UnicodeDecodeError:
        return f"Error: '{path}' is not valid UTF-8 text."
    except json.JSONDecodeError as e:
        return f"Error: '{path}' contains invalid JSON: {e}"

