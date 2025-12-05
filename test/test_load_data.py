import pytest
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

from src.load_data import load_text_files

def test_load_data(tmp_path, monkeypatch):
    # tmporary files
    file1 = tmp_path / "file1.txt"
    file2 = tmp_path / "file2.txt"

    file1.write_text("this is first test txt file for load data test", encoding='utf-8')
    file2.write_text("this is second test txt file for load data test", encoding='utf-8')

    # patch env vars
    monkeypatch.setenv("DATA_FOLDER", str(tmp_path))

    documents = load_text_files()

    assert len(documents) == 2
    assert "this is first test txt file for load data test" in documents
    assert "this is second test txt file for load data test" in documents

def test_load_data_ignore_non_txt(tmp_path, monkeypatch):
    (tmp_path / "a.txt").write_text("hello", encoding="utf-8")
    (tmp_path / "b.md").write_text("# markdown", encoding="utf-8")
    (tmp_path / "c.jpg").write_bytes(b"\xff\xd8\xff")

    monkeypatch.setenv("DATA_FOLDER", str(tmp_path))

    docs = load_text_files()

    assert len(docs) == 1
    assert docs[0] == "hello"

def test_folder_missing(monkeypatch):
    monkeypatch.setenv("DATA_FOLDER", "/path/does/not/exist")

    with pytest.raises(FileNotFoundError):
        load_text_files()


def test_env_not_set(monkeypatch):
    # Remove env var
    monkeypatch.delenv("DATA_FOLDER", raising=False)

    with pytest.raises(ValueError):
        load_text_files()