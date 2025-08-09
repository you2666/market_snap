import os
from celery import Celery


def _bool_env(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip() in {"1", "true", "True", "YES", "yes"}


BROKER_URL = os.getenv("CELERY_BROKER_URL", "memory://")
BACKEND_URL = os.getenv("CELERY_RESULT_BACKEND", None) or os.getenv("CELERY_BACKEND_URL", None)

celery_app = Celery("marketsnap", broker=BROKER_URL, backend=BACKEND_URL)

# Eager mode for tests if requested via env var
celery_app.conf.task_always_eager = _bool_env("CELERY_TASK_ALWAYS_EAGER", False)
celery_app.conf.task_eager_propagates = True


