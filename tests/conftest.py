import pathlib
import sys


def ensure_repo_root_on_path() -> None:
    repo_root = pathlib.Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(repo_root))


ensure_repo_root_on_path()


