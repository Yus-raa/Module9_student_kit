"""Small helpers for the Module 9 notebooks (keeps the notebooks short and readable)."""
import contextlib  # temporary log capture
import json  # pretty printing
import logging  # capture log lines
import os  # environment variables
import subprocess  # run commands
import sys  # python path and executable
from pathlib import Path  # portable paths

ROOT = Path(__file__).resolve().parent  # the module9 folder
PROJECT = ROOT / "project" / "solution"  # the finished service
STARTER = ROOT / "project" / "starter"  # the version students complete
if str(PROJECT) not in sys.path:  # make "import aisvc" work in every notebook
    sys.path.insert(0, str(PROJECT))


def make_client(**overrides):
    """A fresh app with quiet console logs; any setting can be overridden. Returns a TestClient."""
    from fastapi.testclient import TestClient  # imported here so the path is set first
    from aisvc.config import Settings
    from aisvc.main import create_app

    settings = Settings(log_to_stdout=False, **overrides)
    app = create_app(settings)
    return TestClient(app)


class _Collector(logging.Handler):
    """Collects the structured fields of every service log line."""

    def __init__(self):
        super().__init__()  # normal handler set-up
        self.rows = []  # the collected log lines (dicts)

    def emit(self, record):
        fields = dict(getattr(record, "fields", {}))  # our extra fields
        fields.update(level=record.levelname)  # add the level
        self.rows.append(fields)  # keep them


@contextlib.contextmanager
def capture_logs():
    """Use as:  with capture_logs() as logs: ...   then logs.rows is a list of dicts."""
    handler = _Collector()  # the collector
    log = logging.getLogger("aisvc")  # the service logger
    log.addHandler(handler)  # start collecting
    try:
        yield handler  # the notebook's code runs here
    finally:
        log.removeHandler(handler)  # stop collecting


def run(args, cwd=None, tail=25, env=None):
    """Run a command, print the last lines of its output and return the exit code."""
    # Inherit the environment and request plain terminal output.
    command_env = os.environ.copy()
    command_env.update(NO_COLOR="1", PY_COLORS="0")
    command_env.update(env or {})
    done = subprocess.run(args, cwd=cwd or PROJECT, capture_output=True,
                          text=True, env=command_env)
    lines = (done.stdout + done.stderr).strip().splitlines()  # everything it printed
    print("\n".join(lines[-tail:]))  # only the end (the summary)
    return done.returncode  # 0 = success


def pretty(obj, limit=900):
    """Print a dict as indented JSON."""
    print(json.dumps(obj, indent=2, default=str)[:limit])  # readable and short
