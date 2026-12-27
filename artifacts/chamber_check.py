"""Replay the independent delivered chamber programs."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile


def main():
    root = Path("artifacts")
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("chamber_tables.py", "chamber_graphs.py"):
            page = root / name
            code = page.read_text()
            p = Path(tmp) / name
            p.write_text(code)
            run = subprocess.run([sys.executable, str(p)], capture_output=True,
                                 text=True, check=True, timeout=45)
            out.append(json.loads(run.stdout))
    assert out[0] == out[1]
    assert len(out[0]["torus"]) == 42
    print(json.dumps({"cases": out[0]["cases"], "torus_chambers": 42,
                      "torus_coordinate_sizes": out[0]["sizes"],
                      "binary_dimensions": out[0]["binary_dimensions"]}, sort_keys=True))
    print("CHAMBER_PROJECTION_CHECKS_PASS")


if __name__ == "__main__":
    main()

