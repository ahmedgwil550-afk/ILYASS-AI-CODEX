import os
from pathlib import Path

IGNORED_DIRS = {".git", ".venv", "node_modules", "__pycache__", "dist", "build"}
TEXT_SUFFIXES = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".html", ".css", ".json",
    ".md", ".txt", ".yml", ".yaml", ".toml", ".swift", ".m", ".mm",
    ".h", ".hpp", ".cpp", ".c", ".java", ".go", ".rs", ".sh",
}


class Workspace:
    def __init__(self):
        configured = os.getenv("WORKSPACE_ROOT", "./workspace")
        self.root = Path(configured).expanduser().resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def list_files(self, limit: int = 250):
        found = []
        for path in self.root.rglob("*"):
            if any(part in IGNORED_DIRS for part in path.parts):
                continue
            if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
                found.append(str(path.relative_to(self.root)))
                if len(found) >= limit:
                    break
        return sorted(found)

    def read_file(self, relative_path: str, max_chars: int = 20000):
        candidate = (self.root / relative_path).resolve()
        if self.root not in candidate.parents:
            raise ValueError("Path is outside the configured workspace")
        if not candidate.is_file() or candidate.suffix.lower() not in TEXT_SUFFIXES:
            raise ValueError("File is not an allowed readable text file")
        return candidate.read_text(encoding="utf-8", errors="replace")[:max_chars]
