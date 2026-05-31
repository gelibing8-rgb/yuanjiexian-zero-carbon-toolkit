# Yuanjiexian Zero Carbon Toolkit

Open-source local workflow tools for producing structured Chinese zero-carbon park content.

This project helps content creators, industrial park consultants, and small teams turn one structured AI draft into publishable assets:

- WeChat article markdown
- image generation prompts
- short-video copy
- WeChat-friendly HTML
- status files for repeatable local workflows
- NotebookLM source documents

The toolkit is designed for low-cost, local-first workflows. It does not require private platform tokens, browser cookies, or paid automation services.

## Why This Project Exists

Zero-carbon park content production usually crosses several tools: ChatGPT, image models, NotebookLM, video editors, and publishing platforms. Without a repeatable workflow, each article becomes manual copying, renaming, checking, and formatting.

This toolkit provides a small, auditable command-line workflow so creators can:

1. keep each topic in a numbered folder;
2. split structured drafts into reusable files;
3. generate clean HTML for publishing;
4. track article, prompt, image, and draft status;
5. build source documents for video summarization tools.

The project is generic. It does not include private articles, credentials, cookies, or unpublished client materials.

## Install

```bash
git clone https://github.com/gelibing8-rgb/yuanjiexian-zero-carbon-toolkit.git
cd yuanjiexian-zero-carbon-toolkit
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Quick Start

Create a numbered run folder:

```bash
yzc init 001 --name "Distributed Solar PV"
```

Put a structured draft into `runs/001/raw.md`, then split it:

```bash
yzc split 001
```

Build WeChat-friendly HTML:

```bash
yzc build-html 001
```

Create a NotebookLM source document:

```bash
yzc notebook-source 001
```

Check current status:

```bash
yzc status 001
```

## Draft Format

The splitter expects a simple structure:

```text
Step A｜公众号文章
...article...

Step B｜绘图 Prompt
Prompt 1:
...long infographic prompt...

Prompt 2:
...WeChat cover prompt...

Prompt 3:
...short video cover prompt...

Step C｜视频传播文案
...video copy...
```

## Folder Layout

```text
runs/
  001/
    raw.md
    article.md
    prompt_long.txt
    prompt_wechat_cover.txt
    prompt_video_cover.txt
    video_copy.md
    publish.html
    notebook_source.md
    status.json
```

## Status Model

The toolkit writes a small `status.json` file for each topic. Typical fields:

- `article_generated`
- `prompts_generated`
- `wechat_formatted`
- `long_image_done`
- `cover_image_done`
- `video_cover_done`
- `draft_saved`
- `blocked`
- `last_error`

## Roadmap

- Add image download watcher adapters.
- Add optional OpenClaw health-check helpers.
- Add export templates for Douyin, WeChat Channels, and Toutiao.
- Add stricter validation for zero-carbon park coordinate coverage: source, grid, load, storage, carbon, data, market, compliance.

## License

MIT.
