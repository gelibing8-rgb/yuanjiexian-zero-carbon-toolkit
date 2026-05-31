from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path


def now_text() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@dataclass
class RunStatus:
    code: str
    concept_name: str = ""
    stage: str = "initialized"
    ok: bool = False
    article_generated: bool = False
    prompts_generated: bool = False
    wechat_formatted: bool = False
    notebook_source_done: bool = False
    long_image_done: bool = False
    cover_image_done: bool = False
    video_cover_done: bool = False
    draft_saved: bool = False
    blocked: bool = False
    last_error: str = ""
    updated_at: str = ""

    def to_json(self) -> str:
        data = asdict(self)
        data["updated_at"] = data["updated_at"] or now_text()
        return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def status_path(run_dir: Path) -> Path:
    return run_dir / "status.json"


def load_status(run_dir: Path) -> dict:
    path = status_path(run_dir)
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_status(run_dir: Path, data: dict) -> None:
    data["updated_at"] = now_text()
    status_path(run_dir).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_status(run_dir: Path, **changes: object) -> dict:
    data = load_status(run_dir)
    data.update(changes)
    save_status(run_dir, data)
    return data
