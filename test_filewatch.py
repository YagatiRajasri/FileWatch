import json
from filewatch import snapshot, baseline, check

def test_snapshot_hashes_files(tmp_path):
    (tmp_path / "a.txt").write_text("hello")
    result = snapshot(str(tmp_path))
    assert "a.txt" in result

def test_no_changes(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    folder = tmp_path / "data"
    folder.mkdir()
    (folder / "a.txt").write_text("hello")
    baseline(str(folder))
    check(str(folder))
    assert "No changes" in capsys.readouterr().out

def test_added_file(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    folder = tmp_path / "data"
    folder.mkdir()
    (folder / "a.txt").write_text("hello")
    baseline(str(folder))
    (folder / "b.txt").write_text("new")
    check(str(folder))
    out = capsys.readouterr().out
    assert "Added" in out and "b.txt" in out

def test_modified_and_deleted(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    folder = tmp_path / "data"
    folder.mkdir()
    (folder / "a.txt").write_text("hello")
    (folder / "b.txt").write_text("bye")
    baseline(str(folder))
    (folder / "a.txt").write_text("changed")
    (folder / "b.txt").unlink()
    check(str(folder))
    out = capsys.readouterr().out
    assert "Modified" in out and "a.txt" in out
    assert "Deleted" in out and "b.txt" in out

def test_subfolder_included(tmp_path):
    sub = tmp_path / "sub"
    sub.mkdir()
    (sub / "deep.txt").write_text("deep")
    result = snapshot(str(tmp_path))
    assert any("deep.txt" in path for path in result)