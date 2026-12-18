from ilyass_coder.project import collect_project_context, list_project_files

def test_reads_supported_source_files(tmp_path):
    (tmp_path / "main.py").write_text("print('hello')", encoding="utf-8")
    (tmp_path / "notes.txt").write_text("ignore", encoding="utf-8")
    context = collect_project_context(tmp_path)
    assert "print('hello')" in context
    assert "notes.txt" not in context
    assert "main.py" in list_project_files(tmp_path)
