import os
from pathlib import Path


def get_products_file_path() -> Path:
    """Return the file path used to store products data.

    Priority order:
    1) PRODUCTS_FILE env var
    2) <repo_root>/data/products.json (created on first write)
    """

    env_path = os.getenv("PRODUCTS_FILE")
    if env_path:
        return Path(env_path).expanduser().resolve()

    # Default to repository root / data / products.json
    return Path(__file__).resolve().parents[2] / "data" / "products.json"


