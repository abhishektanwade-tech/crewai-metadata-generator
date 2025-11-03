import json
from pathlib import Path
import tempfile

from crewai_metadata.file_loader import load_file_content

def test_load_csv(tmp_path):
    p = tmp_path / "sample.csv"
    p.write_text("col1,col2\n1,a\n2,b\n3,c\n")

    out = load_file_content(p, sample_rows=2)
    data = json.loads(out)
    assert isinstance(data, list)
    assert len(data) == 2
    assert "col1" in data[0]

def test_missing_file():
    try:
        load_file_content("non_existent_file.xyz")
    except FileNotFoundError:
        assert True
    else:
        assert False, "Expected FileNotFoundError"
