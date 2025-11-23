from __future__ import annotations

import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _run_cli() -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "src/main.py"],
        cwd=PROJECT_ROOT,
        text=True,
        capture_output=True,
        check=False,
    )


def test_cli_runs_and_outputs_core_fields() -> None:
    result = _run_cli()
    assert result.returncode == 0
    out = result.stdout
    for label in [
        "Cardholder Name",
        "Card Number",
        "Expiry",
        "CVV",
        "Country",
        "City",
        "Address",
        "Postal Code",
    ]:
        assert label in out
