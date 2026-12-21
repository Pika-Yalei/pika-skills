"""Render ordered WeChat text blocks from JSON on stdin as an HTML fragment."""

import json
import sys
from html import escape


STYLES = {
    "meta": "margin:4px 6px 22px;color:#70818a;font-size:13px;letter-spacing:1.6px;white-space:pre-wrap",
    "heading": "margin:30px 6px 14px;line-height:1.6;font-size:15px;letter-spacing:2px;color:#94603c",
    "quote": "margin:0;line-height:1.9;font-size:17px;letter-spacing:0.8px;color:#324e5c",
    "p": "margin:0 6px 20px;line-height:1.95;font-size:16px;letter-spacing:0.6px;color:#303b41;text-align:justify",
}
QUOTE_BOX = "background-color:#f1f5f6;border-left:3px solid #79939e;padding:16px 18px;margin:0 6px 28px"


def render_block(block):
    if not isinstance(block, dict) or block.keys() - {"type", "text", "emphasis"}:
        raise ValueError("Expected a block with type, text and optional emphasis")
    kind = block.get("type")
    text = block.get("text")
    if not isinstance(kind, str) or kind not in STYLES:
        raise ValueError(f"Unsupported block type: {kind!r}")
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Missing text")
    content = escape(text)
    if "emphasis" in block:
        phrase = block["emphasis"]
        if kind != "p" or not isinstance(phrase, str) or not phrase or phrase not in text:
            raise ValueError("Emphasis must match text in a paragraph")
        before, match, after = text.partition(phrase)
        content = f'{escape(before)}<strong style="color:#94603c">{escape(match)}</strong>{escape(after)}'
    if kind == "heading":
        content = f"<strong>{content}</strong>"
    content = content.replace("\n", "<br>")
    paragraph = f'<p style="{STYLES[kind]}">{content}</p>'
    if kind == "quote":
        return f'<section style="{QUOTE_BOX}">{paragraph}</section>'
    return paragraph


def render(blocks):
    if not isinstance(blocks, list) or not blocks:
        raise ValueError("Expected a nonempty array of text blocks")
    body = "".join(render_block(block) for block in blocks)
    return f'<section style="padding:0 4px;overflow-wrap:anywhere">{body}</section>'


if __name__ == "__main__":
    try:
        print(render(json.load(sys.stdin)))
    except ValueError as error:
        sys.exit(f"article.py: {error}")
