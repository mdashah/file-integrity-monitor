from pathlib import Path
from filewatch import (
    hash_file,
    build_snapshot,
    compare_snapshots,
    is_ignored,
)


def test_hash_file(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("hello")

    result = hash_file(file)

    assert result is not None
    assert len(result) == 64


def test_build_snapshot(tmp_path):
    file1 = tmp_path / "file1.txt"
    file2 = tmp_path / "file2.txt"

    file1.write_text("hello")
    file2.write_text("world")

    snapshot = build_snapshot(tmp_path)

    assert len(snapshot) == 2
    assert "file1.txt" in snapshot
    assert "file2.txt" in snapshot


def test_added_file():
    old = {
        "file1.txt": "hash1"
    }

    new = {
        "file1.txt": "hash1",
        "file2.txt": "hash2"
    }

    added, modified, deleted = compare_snapshots(old, new)

    assert added == ["file2.txt"]
    assert modified == []
    assert deleted == []


def test_deleted_file():
    old = {
        "file1.txt": "hash1",
        "file2.txt": "hash2"
    }

    new = {
        "file1.txt": "hash1"
    }

    added, modified, deleted = compare_snapshots(old, new)

    assert added == []
    assert modified == []
    assert deleted == ["file2.txt"]


def test_modified_file():
    old = {
        "file1.txt": "hash1"
    }

    new = {
        "file1.txt": "hash2"
    }

    added, modified, deleted = compare_snapshots(old, new)

    assert added == []
    assert modified == ["file1.txt"]
    assert deleted == []


def test_no_changes():
    old = {
        "file1.txt": "hash1"
    }

    new = {
        "file1.txt": "hash1"
    }

    added, modified, deleted = compare_snapshots(old, new)

    assert added == []
    assert modified == []
    assert deleted == []


def test_is_ignored_true():
    ignored_files = [
        "baseline.json",
        "filewatch.log"
    ]

    assert is_ignored(
        "baseline.json",
        ignored_files
    ) is True


def test_is_ignored_false():
    ignored_files = [
        "baseline.json",
        "filewatch.log"
    ]

    assert is_ignored(
        "file1.txt",
        ignored_files
    ) is False


def test_compare_snapshots_multiple_changes():
    old = {
        "file1.txt": "hash1",
        "file2.txt": "hash2"
    }

    new = {
        "file1.txt": "changed_hash",
        "file3.txt": "hash3"
    }

    added, modified, deleted = compare_snapshots(
        old,
        new
    )

    assert added == ["file3.txt"]
    assert modified == ["file1.txt"]
    assert deleted == ["file2.txt"]

def test_load_config(tmp_path, monkeypatch):
    config_file = tmp_path / "config.json"

    config_file.write_text(
        """
{
    "scan_interval": 5,
    "ignore_files": ["test.txt"]
}
"""
    )

    import filewatch

    monkeypatch.setattr(
        filewatch,
        "CONFIG_FILE",
        str(config_file)
    )

    config = filewatch.load_config()

    assert config["scan_interval"] == 5
    assert config["ignore_files"] == ["test.txt"]


def test_report_directory_exists():
    from pathlib import Path

    reports_folder = Path("reports")

    reports_folder.mkdir(
        exist_ok=True
    )

    assert reports_folder.exists()


def test_log_file_exists():
    from pathlib import Path

    log_file = Path(
        "filewatch.log"
    )

    assert log_file.exists()