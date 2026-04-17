import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "src" / "echo_args.py"


def test_echo_args_prints_space_joined_argv() -> None:
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "a", "b", "c"],
        capture_output=True,
        text=True,
    )
    assert result.stdout == "a b c\n"
    assert result.returncode == 0
