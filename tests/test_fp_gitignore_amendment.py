"""Run exact-approval cases under the connected gate's pinned runtime."""
import ast
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / 'tests/fp_gitignore_amendment_cases.py'
TREE = ast.parse(CASES.read_text())
CASE_IDS = [f'{cls.name}.{method.name}' for cls in TREE.body if isinstance(cls, ast.ClassDef)
            for method in cls.body if isinstance(method, ast.FunctionDef)
            and method.name.startswith('test_')]
assert CASE_IDS, 'exact-approval case inventory must not be empty'


@pytest.mark.parametrize('case', CASE_IDS)
def test_gitignore_amendment(case):
    result = subprocess.run(['bash', str(ROOT / 'scripts/fp/run-python.sh'), str(CASES), case],
                            cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
