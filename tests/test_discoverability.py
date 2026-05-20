import subprocess
from pathlib import Path

ROOT = Path(__file__).parent.parent

def test_fixture_test_discovered() -> None:
    result = subprocess.run(
        ["pytest", "--collect-only", "-q"],
        cwd=ROOT,
        capture_output=True,
        timeout=30,
    )
    out = result.stdout.decode()
    assert "test_smoke" in out
