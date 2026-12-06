"""Default Ukrainian titles for admonitions without an explicit title.

`!!! tip` becomes `!!! tip "Практична порада"`. Blocks that already have a
title (including an empty one, `!!! tip ""`) are left as they are.
Fenced code blocks are skipped so syntax examples stay unchanged.
"""

import re

TITLES = {
    "abstract": "Коротко",
    "info": "Контекст",
    "note": "Чому так",
    "tip": "Практична порада",
    "example": "Практика",
    "warning": "Увага",
    "danger": "Небезпека",
    "bug": "Моя помилка",
    "question": "Перевір себе",
    "success": "Готово, коли",
}

ADMONITION = re.compile(
    r"^(?P<indent>\s*)(?P<marker>!!!|\?\?\?\+?)\s+(?P<type>[a-z]+)\s*$"
)
FENCE = re.compile(r"^\s*(```|~~~)")


def on_page_markdown(markdown, **kwargs):
    lines = markdown.split("\n")
    fence = None
    for i, line in enumerate(lines):
        match = FENCE.match(line)
        if match:
            token = match.group(1)
            if fence is None:
                fence = token
            elif fence == token:
                fence = None
            continue
        if fence is not None:
            continue
        m = ADMONITION.match(line)
        if m and m["type"] in TITLES:
            lines[i] = f'{m["indent"]}{m["marker"]} {m["type"]} "{TITLES[m["type"]]}"'
    return "\n".join(lines)
