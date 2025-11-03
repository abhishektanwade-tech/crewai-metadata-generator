import pandas as pd
from pathlib import Path
from typing import Union

def load_file_content(file_path: Union[str, Path], sample_rows: int = 10) -> str:
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    ext = file_path.suffix.lower().lstrip('.')

    if ext == "csv":
        df = pd.read_csv(file_path)
        return df.head(sample_rows).to_json(orient="records")
    elif ext in ("xlsx", "xls"):
        df = pd.read_excel(file_path)
        return df.head(sample_rows).to_json(orient="records")
    elif ext in ("json",):
        return file_path.read_text(encoding="utf-8")
    elif ext in ("txt", "sql"):
        return file_path.read_text(encoding="utf-8")
    else:
        raise ValueError(f"Unsupported file type: {ext}")
