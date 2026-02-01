from pathlib import Path
import json
from typing import Any, Dict


def load_json(file_path: Path) -> Dict[str, Any]:
    """Load a JSON file and return its contents."""
    with file_path.open(encoding="utf-8") as file_handler:
        return json.load(file_handler)

