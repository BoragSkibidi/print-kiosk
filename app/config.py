import os
import tomllib
from pathlib import Path


def load_config() -> dict:
    path = Path(os.environ.get("KIOSK_CONFIG", "deploy/config.pi.toml"))

    with open(path, "rb") as f:
        cfg = tomllib.load(f)

    for kind, rule in cfg["price"].items():
        if rule["pesos"] <= 0 or rule["pages"] <= 0:
            raise ValueError(f"price.{kind}: pesos and pages must be > 0")

    return cfg