""" Tests for the command-line entry point. """

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import truecolortools.strings as tr

REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_TCT = REPO_ROOT / 'runTCT.py'


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    python_path = [str(REPO_ROOT / 'src')]
    if env.get('PYTHONPATH'):
        python_path.append(env['PYTHONPATH'])
    env['PYTHONPATH'] = os.pathsep.join(python_path)
    return subprocess.run(
        [sys.executable, str(RUN_TCT), *args],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )


def test_help_lists_all_languages():
    result = _run_cli('--help')

    assert result.returncode == 0, result.stderr
    choices = '{' + ','.join(tr.langs.values()) + '}'
    assert choices in result.stdout, result.stdout


def test_unknown_language_is_rejected():
    result = _run_cli('--lang', 'xx')

    assert result.returncode == 2, result.stderr
    assert 'invalid choice' in result.stderr, result.stderr


def test_import_does_not_launch_gui():
    spec = importlib.util.spec_from_file_location('tct_runTCT', RUN_TCT)
    assert spec is not None and spec.loader is not None

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    assert callable(module.main)
