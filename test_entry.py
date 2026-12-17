import os, subprocess, tempfile
from main import FORMULA

def test_formula():
    for term in ["SUBJECTS:", "[First name]", "[Company]", "[specific trigger",
                 "[Product]", "[Peer company]", "15-minute",
                 "FOLLOW-UP (day 3)", "close the loop", "RULES:"]:
        assert term in FORMULA, term
    assert len(FORMULA) <= 1000, len(FORMULA)
    with tempfile.TemporaryDirectory() as d:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=d)
        subprocess.run(["python3", "main.py"], check=True, env=env,
                       cwd=os.path.dirname(os.path.abspath(__file__)))
        got = open(os.path.join(d, "entry.txt"), encoding="utf-8").read()
        assert got == FORMULA + "\n"

if __name__ == "__main__":
    test_formula()
    print("chars", len(FORMULA))
    print("all checks pass")
