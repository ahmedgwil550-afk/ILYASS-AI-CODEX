import os
from pathlib import Path

IGNORED_DIRS = {".git", ".venv", "node_modules", "__pycache__", "dist", "build"}
BLOCKED_NAMES = {".env", ".env.local", ".env.production", "secrets.json", "credentials.json"}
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

    def _is_allowed(self, path: Path):
        if any(part in IGNORED_DIRS for part in path.parts):
            return False
        if path.name.lower() in BLOCKED_NAMES or path.name.lower().startswith(".env."):
            return False
        return path.suffix.lower() in TEXT_SUFFIXES

    def list_files(self, limit: int = 250):
        found = []
        for path in sorted(self.root.rglob("*")):
            if not path.is_file() or not self._is_allowed(path):
                continue
            try:
                if path.stat().st_size > 1_000_000:
                    continue
            except OSError:
                continue
            found.append(str(path.relative_to(self.root)))
            if len(found) >= limit:
                break
        return found

    def read_file(self, relative_path: str, max_chars: int = 20000):
        candidate = (self.root / relative_path).resolve()
        if self.root not in candidate.parents:
            raise ValueError("Path is outside the configured workspace")
        if not candidate.is_file() or not self._is_allowed(candidate):
            raise ValueError("File is not an allowed readable project file")
        if candidate.stat().st_size > 1_000_000:
            raise ValueError("File is too large to read")
        return candidate.read_text(encoding="utf-8", errors="replace")[:max_chars]

    def read_project_context(self, max_chars: int = 30000, max_files: int = 80):
        sections = []
        used = 0
        for relative_path in self.list_files(limit=max_files):
            try:
                content = self.read_file(relative_path, max_chars=max_chars)
            except (OSError, ValueError):
                continue
            section = f"\n--- FILE: {relative_path} ---\n{content}\n"
            if used + len(section) > max_chars:
                sections.append("\n[Project context truncated at configured limit.]")
                break
            sections.append(section)
            used += len(section)
        return "".join(sections)
