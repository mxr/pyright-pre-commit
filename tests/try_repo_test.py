from __future__ import annotations

from testing.try_repo import try_repo


def test_try_repo(tmp_path):
    proc = try_repo(
        "pyright", {"good.py": "x: int = 1\n", "bad.py": 'x: int = "a"\n'}, tmp_path
    )

    assert proc.returncode == 1, proc.stdout
    assert "bad.py:1:10 - error" in proc.stdout
    assert "good.py:" not in proc.stdout
    assert "1 error, 0 warnings" in proc.stdout
