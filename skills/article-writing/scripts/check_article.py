#!/usr/bin/env python3
"""Check article drafts/posts against spacemanmeow.github.io writing conventions.

Usage:
    python3 skills/article-writing/scripts/check_article.py path/to/article.md [more.md ...]

Exit status is 1 when any FAIL is reported.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

APP_TAGS = {
    "Meow Todo",
    "Meow Habits",
    "Meow Money",
    "Meow Mood Diary",
    "Meow FM",
    "Only Clock",
    "One Widget",
    "Crosshair Aim",
    "System Monitor",
    "CPU Monitor",
    "Floating Assistant",
}

BAD_TAGS = {
    "Meow Mood",
    "Meow Todo List",
    "To Do List",
    "CPU 监测",
    "技术解析",
}

LANG_SUFFIXES = ("zh", "id", "ms", "th")
CJK = r"[\u4e00-\u9fff]"

AI_PHRASES = [
    "直接结论：",
    "依据：",
    "实操上",
    "判断顺序是：",
    "这里必须先回答一个高频问题：",
    "换句话说",
    "具体落地时",
    "这些标准也解释了为什么",
    "从原理对应到功能，可以更清楚地看出",
    "本文按",
    "本文的定义",
    "截至目前",
    "综上所述",
    "总而言之",
    "值得注意的是",
    "不难发现",
    "建议找母语者确认",
    "交给你定",
]

DATE_SELF_NARRATION = re.compile(r"截至\s*20\d{2}\s*年")
BODY_DATE_SELF_NARRATION = re.compile(r"(?:截至目前|截至\s*20\d{2}\s*年)")
CJK_SPACE_CJK = re.compile(rf"({CJK})[ \t]+({CJK})")
BOLD_SPACE_CJK = re.compile(r"\*\*[ \t]+(?={CJK})")
FENCE = re.compile(r"```.*?```", re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")
MD_LINK = re.compile(r"\]\((/[^)\s#?]+)")
DATE_FIELD = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} [+-]\d{4}$")
DAY_FIELD = re.compile(r"^\d{4}-\d{2}-\d{2}$")
BARE_AMP = re.compile(r"&(?!amp;|#\d+;|#x[0-9a-fA-F]+;)")

# posts/guides 不把跨语言词义对照或翻译解释当作正文内容（SEO-I18N-PLAYBOOK §1 红线 15）
TRANSLATION_COMPARISON_PATTERNS = [
    re.compile(r"^\|\s*(?:English form|英文写法|Bentuk Inggris|Bentuk Inggeris|รูปภาษาอังกฤษ)\s*\|", re.I),
    re.compile(r"Chinese equivalent|中文对应|Padanan Indonesia|Padanan Melayu|คำที่ใช้ในไทย", re.I),
    re.compile(r"^### .*(?:What does .* mean in Chinese|中文叫什么|dalam bahasa (?:Indonesia|Melayu)\?|ในภาษาไทยแปลว่าอะไร|แปลว่าอะไร\?)", re.I),
    re.compile(r"^## .*(?:中文说法|how people write it|dalam bahasa (?:Indonesia|Melayu)|ในภาษาไทยแปลว่าอะไร)", re.I),
]

FAQ_HEADING_MARKERS = (
    "常见问题",
    "Frequently asked questions",
    "Pertanyaan umum",
    "Soalan lazim",
    "คำถามที่พบบ่อย",
)


class Report:
    def __init__(self, name: str) -> None:
        self.name = name
        self.failures: List[str] = []
        self.warnings: List[str] = []

    def fail(self, message: str) -> None:
        self.failures.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def render(self) -> str:
        lines = [f"{self.name}: FAIL={len(self.failures)} WARN={len(self.warnings)}"]
        lines.extend(f"  [FAIL] {item}" for item in self.failures)
        lines.extend(f"  [WARN] {item}" for item in self.warnings)
        if not self.failures and not self.warnings:
            lines.append("  OK")
        return "\n".join(lines)


def strip_code(text: str) -> str:
    text = FENCE.sub("CODEBLOCK", text)
    return INLINE_CODE.sub("CODE", text)


def parse_frontmatter(text: str, report: Report) -> Tuple[Dict[str, str], str, int]:
    if not text.startswith("---\n"):
        report.fail("缺少 YAML front matter（文件必须以 --- 开头）")
        return {}, text, 1
    match = re.search(r"\n---\s*\n", text[4:])
    if not match:
        report.fail("YAML front matter 未闭合")
        return {}, text, 1
    end = 4 + match.start()
    raw = text[4:end]
    body_start = end + len("\n---\n")
    body = text[body_start:]
    body_start_line = text[:body_start].count("\n") + 1
    fields: Dict[str, str] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields, body, body_start_line


def parse_tags(raw: str) -> List[str]:
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        raw = raw[1:-1]
    return [tag.strip().strip('"').strip("'") for tag in raw.split(",") if tag.strip()]


def detect_lang(path: Path, fields: Dict[str, str]) -> str:
    lang = fields.get("lang", "").strip()
    if lang:
        return lang
    parts = set(path.parts)
    for lang in LANG_SUFFIXES:
        if lang in parts:
            return lang
    stem = path.stem
    for lang in LANG_SUFFIXES:
        if stem.endswith(f"-{lang}"):
            return lang
    return "en"


def article_slug(path: Path, lang: str) -> str:
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
    if lang != "en" and slug.endswith(f"-{lang}"):
        slug = slug[: -(len(lang) + 1)]
    return slug


def check_frontmatter(path: Path, fields: Dict[str, str], body: str, report: Report) -> str:
    is_glossary = any(part.startswith("_glossary") for part in path.parts)

    for key in ("title", "description", "lang"):
        if not fields.get(key):
            report.fail(f"front matter 缺少 `{key}`")

    if not is_glossary:
        for key in ("date", "layout", "tags"):
            if not fields.get(key):
                report.fail(f"front matter 缺少 `{key}`")
        if not fields.get("image") and not fields.get("cover"):
            report.fail("文章缺少 `image` 或 `cover`")
        if not fields.get("last_modified_at"):
            report.warn("建议填写 `last_modified_at`")

    date = fields.get("date")
    if date and not DATE_FIELD.match(date):
        report.fail(f"`date` 格式应为 YYYY-MM-DD HH:MM:SS +0800，实际为 `{date}`")

    modified = fields.get("last_modified_at")
    if modified and not DAY_FIELD.match(modified):
        report.fail(f"`last_modified_at` 格式应为 YYYY-MM-DD，实际为 `{modified}`")

    title = fields.get("title", "")
    if len(title) > 60:
        report.fail(f"title 超过 60 字符（{len(title)}）")

    description = fields.get("description", "")
    if len(description) > 160:
        report.fail(f"description 超过 160 字符（{len(description)}）")
    elif len(description) < 150:
        report.warn(f"description 只有 {len(description)} 字符，SEO 建议 150–160")
    if BARE_AMP.search(description):
        report.fail("description 含裸 `&`，请写 `and` 或 `&amp;`")

    tags = parse_tags(fields.get("tags", ""))
    if tags:
        if not (set(tags) & APP_TAGS):
            report.fail("tags 至少需要一个规范产品标签（11 个 App 英文品牌名之一）")
        bad = set(tags) & BAD_TAGS
        if bad:
            report.fail(f"使用了不收敛或变体标签：{', '.join(sorted(bad))}")
        chinese_tags = [tag for tag in tags if re.search(CJK, tag)]
        if chinese_tags:
            report.fail(f"tags 必须统一英文品牌名，发现中文标签：{', '.join(chinese_tags)}")
        if len(tags) > 8:
            report.warn(f"tags 有 {len(tags)} 个，建议收敛")
    return article_slug(path, detect_lang(path, fields))


def check_cover(path: Path, fields: Dict[str, str], slug: str, report: Report) -> None:
    cover = fields.get("cover") or fields.get("image") or ""
    if not cover.startswith("/assets/images/covers/"):
        if cover:
            report.warn(f"`image` 指向非 cover 路径：{cover}")
        return

    name = Path(cover).stem
    if name != slug:
        report.fail(f"封面 slug `{name}` 与文章 slug `{slug}` 不一致")
    asset = Path(__file__).resolve().parents[3] / cover.lstrip("/")
    if not asset.exists():
        if "seo/drafts" in str(path):
            report.warn(f"封面原图尚未生成：{asset}")
        else:
            report.fail(f"封面原图不存在：{asset}")


def check_no_translation_comparison(path: Path, body: str, body_start_line: int, report: Report) -> None:
    """Fail posts/guides that turn word-form comparison into article content."""
    if "/_posts/" not in f"/{path.as_posix()}":
        return
    for idx, line in enumerate(body.splitlines(), body_start_line):
        if any(pattern.search(line) for pattern in TRANSLATION_COMPARISON_PATTERNS):
            report.fail(
                f"第 {idx} 行出现跨语言词义对照/翻译解释，posts 正文应直接解释概念：{line.strip()[:100]}"
            )


def check_body(path: Path, body: str, lang: str, body_start_line: int, report: Report) -> None:
    check_no_translation_comparison(path, body, body_start_line, report)
    clean = strip_code(body)
    lines = clean.splitlines()

    for idx, line in enumerate(lines, body_start_line):
        if CJK_SPACE_CJK.search(line):
            report.fail(f"第 {idx} 行存在汉字之间的多余空格")
        if BOLD_SPACE_CJK.search(line):
            report.fail(f"第 {idx} 行加粗关键词后有多余空格")

    for phrase in AI_PHRASES:
        if phrase in clean:
            report.fail(f"出现明显 AI 式套话：`{phrase}`")

    if DATE_SELF_NARRATION.search(clean):
        report.fail("正文出现时效自述（如“截至 2026 年 12 月”），应移到 front matter 或改明确核对时间")
    if BODY_DATE_SELF_NARRATION.search(clean) and "核对时间" not in clean:
        report.warn("正文出现日期表述，请确认是“核对时间”而非时效自述")

    contrast_count = clean.count("而是") + clean.count("而不是")
    if contrast_count > 10:
        report.warn(f"“不是 X，而是 Y / 而不是”结构出现 {contrast_count} 次，检查是否排比腔过重")
    if "llms.txt" in clean:
        report.warn("正文出现 llms.txt；站点不为 GEO 分数新增或承诺该文件")
    if "ICP" in clean or "工商" in clean:
        report.warn("海外工作室场景通常不适用 ICP/工商全称，请核对")

    for match in MD_LINK.finditer(clean):
        target = match.group(1)
        if lang == "en":
            if re.match(r"^/(zh|id|ms|th)/", target):
                report.fail(f"英文正文出现非 EN 内链：{target}")
        elif target.startswith("/") and not target.startswith(f"/{lang}/"):
            if not target.startswith("/assets/"):
                report.fail(f"{lang} 正文内链应以 /{lang}/ 开头：{target}")

    headings = [line.strip() for line in lines if line.startswith("## ") or line.startswith("### ")]
    for heading, count in Counter(headings).items():
        if count > 1:
            report.fail(f"重复标题：{heading}")

    in_faq = False
    for line in lines:
        if line.startswith("## "):
            in_faq = any(marker.lower() in line.lower() for marker in FAQ_HEADING_MARKERS)
            continue
        if in_faq and line.startswith("### ") and not line.rstrip().endswith(("？", "?")):
            report.warn(f"FAQ 标题不是问句：{line.strip()}")


def check_file(path: Path) -> Report:
    report = Report(str(path))
    if not path.exists():
        report.fail("文件不存在")
        return report
    if path.suffix.lower() != ".md":
        report.fail("不是 Markdown 文件")
        return report

    text = path.read_text(encoding="utf-8")
    fields, body, body_start_line = parse_frontmatter(text, report)
    if not fields:
        return report

    slug = check_frontmatter(path, fields, body, report)
    check_cover(path, fields, slug, report)
    check_body(path, body, detect_lang(path, fields), body_start_line, report)
    return report


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="检查文章是否符合 spacemanmeow.github.io 写作与 front matter 规则")
    parser.add_argument("files", nargs="+", help="待检查的 Markdown 文件路径")
    args = parser.parse_args(list(argv) if argv is not None else None)

    reports = [check_file(Path(raw)) for raw in args.files]
    for report in reports:
        print(report.render())
        print()

    total_fail = sum(len(report.failures) for report in reports)
    total_warn = sum(len(report.warnings) for report in reports)
    print(f"TOTAL: FAIL={total_fail} WARN={total_warn}")
    return 1 if total_fail else 0


if __name__ == "__main__":
    sys.exit(main())
