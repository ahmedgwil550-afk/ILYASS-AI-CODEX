from app.services.workspace import Workspace

def test_workspace_lists_only_supported_text_files(tmp_path, monkeypatch):
    (tmp_path / "hello.py").write_text("print('hi')", encoding="utf-8")
    (tmp_path / "image.png").write_bytes(b"not an image")
    (tmp_path / ".env").write_text("SECRET=value", encoding="utf-8")
    (tmp_path / "credentials.json").write_text('{"token":"hidden"}', encoding="utf-8")
    monkeypatch.setenv("WORKSPACE_ROOT", str(tmp_path))
    workspace = Workspace()
    files = workspace.list_files()
    assert "hello.py" in files
    assert "image.png" not in files
    assert ".env" not in files
    assert "credentials.json" not in files

def test_workspace_rejects_paths_outside_root(tmp_path, monkeypatch):
    root = tmp_path / "workspace"
    root.mkdir()
    outside = tmp_path / "outside.py"
    outside.write_text("private", encoding="utf-8")
    monkeypatch.setenv("WORKSPACE_ROOT", str(root))
    workspace = Workspace()
    try:
        workspace.read_file("../outside.py")
        assert False, "Expected path validation to reject traversal"
    except ValueError:
        pass
