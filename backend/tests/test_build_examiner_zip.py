import subprocess
import re
from pathlib import Path


def test_build_examiner_zip_dry_run_succeeds_for_current_checkout():
    repo_root = Path(__file__).resolve().parents[2]
    script_path = repo_root / "build-examiner-zip.ps1"

    result = subprocess.run(
        [
            "powershell",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(script_path),
            "-DryRun",
        ],
        cwd=repo_root,
        capture_output=True,
        text=True,
        timeout=20,
    )

    assert result.returncode == 0, result.stderr or result.stdout
    assert "Dry run only. No zip written." in result.stdout
    match = re.search(r"Included bytes:\s*([0-9,]+)", result.stdout)
    assert match is not None, result.stdout
    included_bytes = int(match.group(1).replace(",", ""))
    assert included_bytes > 4_000_000_000
