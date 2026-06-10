from pathlib import Path


def write_txt_output(content: str, output_path: str = "verdict_output.txt") -> str:
    path = Path(output_path)
    path.write_text(content, encoding="utf-8")
    return str(path.resolve())