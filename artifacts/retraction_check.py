"""Extract and run both delivered supplements from the archived files alone."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile


def main():
    root = Path("artifacts")
    with tempfile.TemporaryDirectory() as tmp:
        results = []
        for name in ("retraction_words.py", "retraction_matrices.py"):
            page = root / name
            code = page.read_text()
            path = Path(tmp) / name
            path.write_text(code)
            run = subprocess.run([sys.executable, str(path)], text=True,
                                 capture_output=True, check=True, timeout=45)
            results.append(json.loads(run.stdout))
    for a, b in zip(results[0]["cases"], results[1]["cases"], strict=True):
        assert a["k"] == b["k"]
        assert a["degree"] == b["degree"]
        assert a["leading_word"] == b["leading_word"]
        assert all(a["leading_coefficient"] % int(p) == z
                   for p, z in b["matrix_coefficients"].items())
    assert len(results[0]["cases"]) == 4
    print(json.dumps(results, sort_keys=True))
    print("RETRACTIBLE_GROUP_CHECKS_PASS")


if __name__ == "__main__":
    main()

