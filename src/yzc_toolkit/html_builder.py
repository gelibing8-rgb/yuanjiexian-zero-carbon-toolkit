from __future__ import annotations

import html
import re


BAD_TOKENS = ("此处插入", "待补图", "待完善", "TODO", "占位")


INTRO_HTML = """
<section style="margin:0 0 18px 0;">
  <div style="margin:0 0 16px 0;padding:14px 16px;background:#eef6fb;border-left:4px solid #1f3a5f;border-radius:8px;">
    <p style="margin:0 0 6px 0;font-size:18px;font-weight:700;color:#1f3a5f;">【本文一句话理解】</p>
    <p style="margin:0;font-size:15px;line-height:1.75;color:#3f3f3f;">从园区场景出发，说明概念位置、运行逻辑、落地边界与实操关注点。</p>
  </div>
  <div style="margin:0 0 18px 0;padding:12px 14px;background:#f6f8fb;border-left:3px solid #8c3d2e;border-radius:8px;">
    <p style="margin:0 0 8px 0;font-size:18px;font-weight:700;color:#8c3d2e;">【系列导读】</p>
    <p style="margin:0;font-size:14px;line-height:1.85;color:#3f3f3f;">本系列以“源—网—荷—储—碳—数—市—规”八维坐标拆解零碳园区，强调工程落地、交易边界和合规风控。</p>
  </div>
</section>
""".strip()


def clean_article(text: str) -> str:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").splitlines()
    cleaned = [line for line in lines if not any(token in line for token in BAD_TOKENS)]
    if cleaned and cleaned[0].lstrip().startswith("#"):
        cleaned = cleaned[1:]
    return "\n".join(cleaned).strip()


def paragraph_html(line: str) -> str:
    escaped = html.escape(line.strip())
    if not escaped:
        return ""
    if re.match(r"^[一二三四五六七八九十]+、", escaped):
        return f'<p style="margin:22px 0 10px 0;font-size:18px;font-weight:700;color:#1f3a5f;line-height:1.7;">{escaped}</p>'
    if re.match(r"^（[一二三四五六七八九十]+）", escaped):
        return f'<p style="margin:16px 0 8px 0;font-size:16px;font-weight:700;color:#8c3d2e;line-height:1.7;">{escaped}</p>'
    if "风险" in escaped or "边界" in escaped:
        return f'<blockquote style="margin:12px 0;padding:8px 12px;border-left:3px solid #8c3d2e;background:#faf7f5;color:#3f3f3f;font-size:15px;line-height:1.8;">{escaped}</blockquote>'
    return f'<p style="margin:10px 0;font-size:15px;line-height:1.8;color:#3f3f3f;">{escaped}</p>'


def build_html(article_text: str) -> str:
    article = clean_article(article_text)
    blocks = [INTRO_HTML]
    blocks.extend(block for line in article.split("\n") if (block := paragraph_html(line)))
    body = "\n".join(blocks)
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Yuanjiexian Publish Draft</title>
</head>
<body>
<article style="max-width:860px;margin:0 auto;padding:0;background:#ffffff;">
{body}
</article>
</body>
</html>
"""
