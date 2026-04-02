from __future__ import annotations

from collections.abc import Sequence


def format_number(value: int | float) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def render_table(headers: Sequence[str], rows: Sequence[Sequence[object]]) -> str:
    string_rows = [[str(cell) for cell in row] for row in rows]
    widths = [len(header) for header in headers]
    for row in string_rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))

    def border() -> str:
        return "+" + "+".join("-" * (width + 2) for width in widths) + "+"

    def render_row(values: Sequence[str]) -> str:
        padded = [f" {value.ljust(width)} " for value, width in zip(values, widths, strict=True)]
        return "|" + "|".join(padded) + "|"

    lines = [border(), render_row(headers), border()]
    lines.extend(render_row(row) for row in string_rows)
    lines.append(border())
    return "\n".join(lines)
