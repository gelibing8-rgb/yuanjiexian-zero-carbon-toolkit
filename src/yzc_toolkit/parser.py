from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class SplitResult:
    article: str
    prompt_long: str
    prompt_wechat_cover: str
    prompt_video_cover: str
    video_copy: str


def _is_step(line: str, letter: str) -> bool:
    return re.match(rf"^\s*Step\s*{letter}\b", line, re.IGNORECASE) is not None


def _prompt_target(line: str) -> tuple[str | None, str]:
    patterns = [
        (r"^\s*Prompt\s*1\s*[:：]\s*(.*)$", "prompt_long"),
        (r"^\s*Prompt\s*2\s*[:：]\s*(.*)$", "prompt_wechat_cover"),
        (r"^\s*Prompt\s*3\s*[:：]\s*(.*)$", "prompt_video_cover"),
        (r"^\s*长图\s*Prompt\s*[:：]\s*(.*)$", "prompt_long"),
        (r"^\s*公众号封面图\s*Prompt\s*[:：]\s*(.*)$", "prompt_wechat_cover"),
        (r"^\s*短视频封面图\s*Prompt\s*[:：]\s*(.*)$", "prompt_video_cover"),
    ]
    for pattern, target in patterns:
        match = re.match(pattern, line, re.IGNORECASE)
        if match:
            return target, match.group(1)
    return None, ""


def _clean(lines: list[str]) -> str:
    text = "\n".join(lines).strip()
    return text + "\n" if text else ""


def split_raw(text: str) -> SplitResult:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    section = ""
    prompt = ""
    buckets: dict[str, list[str]] = {
        "article": [],
        "prompt_long": [],
        "prompt_wechat_cover": [],
        "prompt_video_cover": [],
        "video_copy": [],
    }

    for line in text.split("\n"):
        if _is_step(line, "A"):
            section = "article"
            prompt = ""
            continue
        if _is_step(line, "B"):
            section = "prompts"
            prompt = ""
            continue
        if _is_step(line, "C"):
            section = "video_copy"
            prompt = ""
            continue

        if section == "article":
            buckets["article"].append(line)
            continue

        if section == "prompts":
            target, first_line = _prompt_target(line)
            if target:
                prompt = target
                if first_line.strip():
                    buckets[prompt].append(first_line)
                continue
            if prompt:
                buckets[prompt].append(line)
            continue

        if section == "video_copy":
            buckets["video_copy"].append(line)

    return SplitResult(
        article=_clean(buckets["article"]),
        prompt_long=_clean(buckets["prompt_long"]),
        prompt_wechat_cover=_clean(buckets["prompt_wechat_cover"]),
        prompt_video_cover=_clean(buckets["prompt_video_cover"]),
        video_copy=_clean(buckets["video_copy"]),
    )
