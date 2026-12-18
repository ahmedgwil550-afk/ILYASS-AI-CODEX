from pathlib import Path

ALLOWED_SUFFIXES = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".html", ".css", ".json",
    ".md", ".toml", ".yaml", ".yml", ".swift", ".m", ".mm", ".h",
    ".hpp", ".cpp", ".c"
}
IGNORED_DIRS = {".git", ".venv", "node_modules", "__pycache__"}

def collect_project_context(workspace: Path, max_chars: int = 30000) -> str:
    workspace = workspace.resolve()
    chunks, used = [], 0
    for path in sorted(workspace.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in ALLOWED_SUFFIXES:
            continue
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        try:
            content = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        block = f"\\n--- FILE: {path.relative_to(workspace)} ---\\n{content}\\n"
        if used + len(block) > max_chars:
            chunks.append("\\n[Context truncated at configured limit.]")
            break
        chunks.append(block)
        used += len(block)
    return "".join(chunks)

def list_project_files(workspace: Path):
    workspace = workspace.resolve()
    return [
        str(p.relative_to(workspace))
        for p in sorted(workspace.rglob("*"))
        if p.is_file() and not any(x in IGNORED_DIRS for x in p.parts)
    ]
