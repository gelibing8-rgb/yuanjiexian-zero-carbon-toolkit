from __future__ import annotations

from pathlib import Path


def build_notebook_source(run_dir: Path) -> str:
    article = (run_dir / "article.md").read_text(encoding="utf-8") if (run_dir / "article.md").exists() else ""
    video = (run_dir / "video_copy.md").read_text(encoding="utf-8") if (run_dir / "video_copy.md").exists() else ""
    return f"""# NotebookLM Source

## Use Rule

Use this document as the only source. Do not add cases, data, subsidies, policies, or project returns that are not present below.

## Article

{article.strip()}

## Video Copy

{video.strip()}
"""
