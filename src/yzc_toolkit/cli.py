from __future__ import annotations

import argparse
import json
from pathlib import Path

from .html_builder import build_html
from .notebook import build_notebook_source
from .parser import split_raw
from .status import RunStatus, save_status, update_status


ROOT = Path.cwd()
RUNS_DIR = ROOT / "runs"


def require_code(code: str) -> None:
    if not code.isdigit() or len(code) != 3:
        raise SystemExit("code must be three digits, for example: 001")


def run_dir(code: str) -> Path:
    require_code(code)
    return RUNS_DIR / code


def cmd_init(args: argparse.Namespace) -> None:
    directory = run_dir(args.code)
    directory.mkdir(parents=True, exist_ok=True)
    for name in ["raw.md", "article.md", "prompt_long.txt", "prompt_wechat_cover.txt", "prompt_video_cover.txt", "video_copy.md"]:
        (directory / name).touch(exist_ok=True)
    save_status(directory, json.loads(RunStatus(code=args.code, concept_name=args.name).to_json()))
    print(f"initialized: {directory}")


def cmd_split(args: argparse.Namespace) -> None:
    directory = run_dir(args.code)
    raw = directory / "raw.md"
    if not raw.exists():
        raise SystemExit(f"missing file: {raw}")
    result = split_raw(raw.read_text(encoding="utf-8"))
    (directory / "article.md").write_text(result.article, encoding="utf-8")
    (directory / "prompt_long.txt").write_text(result.prompt_long, encoding="utf-8")
    (directory / "prompt_wechat_cover.txt").write_text(result.prompt_wechat_cover, encoding="utf-8")
    (directory / "prompt_video_cover.txt").write_text(result.prompt_video_cover, encoding="utf-8")
    (directory / "video_copy.md").write_text(result.video_copy, encoding="utf-8")
    update_status(directory, stage="split_done", ok=True, article_generated=bool(result.article), prompts_generated=True, last_error="")
    print(f"split done: {directory}")


def cmd_build_html(args: argparse.Namespace) -> None:
    directory = run_dir(args.code)
    article = directory / "article.md"
    if not article.exists():
        raise SystemExit(f"missing file: {article}")
    html_text = build_html(article.read_text(encoding="utf-8"))
    (directory / "publish.html").write_text(html_text, encoding="utf-8")
    update_status(directory, stage="html_done", ok=True, wechat_formatted=True, last_error="")
    print(f"html done: {directory / 'publish.html'}")


def cmd_notebook_source(args: argparse.Namespace) -> None:
    directory = run_dir(args.code)
    source = build_notebook_source(directory)
    (directory / "notebook_source.md").write_text(source, encoding="utf-8")
    update_status(directory, stage="notebook_source_done", ok=True, notebook_source_done=True, last_error="")
    print(f"notebook source done: {directory / 'notebook_source.md'}")


def cmd_status(args: argparse.Namespace) -> None:
    path = run_dir(args.code) / "status.json"
    if not path.exists():
        raise SystemExit(f"missing file: {path}")
    print(path.read_text(encoding="utf-8"))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="yzc")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init")
    init.add_argument("code")
    init.add_argument("--name", default="")
    init.set_defaults(func=cmd_init)

    split = sub.add_parser("split")
    split.add_argument("code")
    split.set_defaults(func=cmd_split)

    html_cmd = sub.add_parser("build-html")
    html_cmd.add_argument("code")
    html_cmd.set_defaults(func=cmd_build_html)

    notebook = sub.add_parser("notebook-source")
    notebook.add_argument("code")
    notebook.set_defaults(func=cmd_notebook_source)

    status = sub.add_parser("status")
    status.add_argument("code")
    status.set_defaults(func=cmd_status)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
