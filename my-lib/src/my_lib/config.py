# my-lib/src/my_lib/config.py
from pathlib import Path

import yaml


def load_config(config_path: str = "config.yaml") -> dict:
    """YAMLファイルを読み込むロジック"""
    path = Path(config_path)
    if not path.exists():
        # ファイルがない場合はデフォルト値を返す
        return {"default_name": "Stranger", "shout": False}

    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)
