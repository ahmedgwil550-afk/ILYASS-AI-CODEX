from app.services.workspace import Workspace


def test_workspace_lists_only_supported_text_files(tmp_path, monkeypatch):
    (tmp_path / "hello.py").write_text("print('hi')", encoding="utf-8")
    (tmp_path / "image.png").write_bytes(b"not an image")
    monkeypatch.setenv("WORKSPACE_ROOT", str(tmp_path))
    workspace = Workspace()
    assert "hello.py" in workspace.list_files()
    assert "image.png" not in workspace.list_files()
