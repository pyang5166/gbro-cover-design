#!/usr/bin/env python3
"""Validate a five-part Douyin cover prompt before browser submission."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


HEADINGS = ["【主体】", "【风格】", "【场景】", "【构图】", "【约束】"]
RATIOS = ("3:4", "4:3", "16:9")


def read_prompt(source: str) -> str:
    if source == "-":
        return sys.stdin.read()
    return Path(source).read_text(encoding="utf-8")


def section(text: str, heading: str) -> str:
    start = text.index(heading) + len(heading)
    later = [text.find(item, start) for item in HEADINGS if text.find(item, start) >= 0]
    end = min(later) if later else len(text)
    return text[start:end].strip()


def validate(text: str, title: str | None, ratio: str | None) -> tuple[list[str], list[str]]:
    passed: list[str] = []
    errors: list[str] = []

    first_line = next((line.strip() for line in text.splitlines() if line.strip()), "")
    if first_line == "请基于我上传的参考图，生成一张抖音视频封面。":
        passed.append("首行任务声明")
    else:
        errors.append("首行必须是：请基于我上传的参考图，生成一张抖音视频封面。")

    counts = {heading: text.count(heading) for heading in HEADINGS}
    if all(count == 1 for count in counts.values()):
        positions = [text.index(heading) for heading in HEADINGS]
        if positions == sorted(positions):
            passed.append("五要素区块齐全且顺序正确")
        else:
            errors.append("五要素区块顺序必须是主体、风格、场景、构图、约束")
    else:
        bad = ", ".join(f"{key}×{value}" for key, value in counts.items() if value != 1)
        errors.append(f"每个五要素区块必须恰好出现一次：{bad}")

    if all(counts[heading] == 1 for heading in HEADINGS):
        for heading in HEADINGS:
            if len(section(text, heading)) < 20:
                errors.append(f"{heading}内容过短，需要写成可见、可检查的画面指令")
        if not any(error.startswith("【") for error in errors):
            passed.append("五要素内容达到最低具体程度")

    present_ratios = [item for item in RATIOS if item in text]
    if len(present_ratios) != 1:
        errors.append(f"提示词必须且只能包含一个画幅比例，当前检测到：{present_ratios or '无'}")
    elif ratio and present_ratios[0] != ratio:
        errors.append(f"提示词比例为 {present_ratios[0]}，但期望比例为 {ratio}")
    else:
        passed.append(f"画幅比例唯一：{present_ratios[0]}")

    if title:
        exact = f'"{title}"'
        if text.count(exact) == 1:
            passed.append("封面标题准确且只出现一次")
        else:
            errors.append(f"封面标题必须以 {exact} 的形式恰好出现一次")

    placeholders = re.findall(r"<[^>\n]+>", text)
    if placeholders:
        errors.append("仍有未替换占位符：" + ", ".join(placeholders[:5]))
    else:
        passed.append("无尖括号占位符")

    if "无水印" in text and "无二维码" in text:
        passed.append("包含基础输出约束")
    else:
        errors.append("约束区必须至少包含“无水印”和“无二维码”")

    return passed, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", nargs="?", default="-", help="UTF-8 prompt file, or - for stdin")
    parser.add_argument("--title", help="Expected cover title without brackets")
    parser.add_argument("--ratio", choices=RATIOS, help="Expected aspect ratio")
    args = parser.parse_args()

    try:
        text = read_prompt(args.prompt)
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: 无法读取提示词：{exc}", file=sys.stderr)
        return 2

    passed, errors = validate(text, args.title, args.ratio)
    for item in passed:
        print(f"PASS: {item}")
    for item in errors:
        print(f"FAIL: {item}", file=sys.stderr)

    if errors:
        print(f"RESULT: {len(errors)} 项未通过", file=sys.stderr)
        return 1
    print(f"RESULT: 全部通过（{len(passed)} 项）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
