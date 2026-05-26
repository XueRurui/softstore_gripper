"""Ensure demo scripts can import the shared servo modules."""

from __future__ import annotations

import sys
from pathlib import Path


def prepare_imports() -> None:
    project_dir = Path(__file__).resolve().parent.parent
    project_dir_text = str(project_dir)
    if project_dir_text not in sys.path:
        sys.path.insert(0, project_dir_text)
