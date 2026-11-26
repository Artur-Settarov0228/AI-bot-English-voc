import html


def esc(text: str | None) -> str:
    """Telegram HTML parse_mode uchun matnni xavfsiz escape qiladi."""
    if not text:
        return ""
    return html.escape(str(text), quote=False)


def split_message(text: str, limit: int = 4000) -> list[str]:
    """Telegram 4096 belgilik limitidan oshgan xabarlarni bo‘laklarga ajratadi."""
    if len(text) <= limit:
        return [text]

    chunks: list[str] = []
    remaining = text
    while len(remaining) > limit:
        split_at = remaining.rfind("\n", 0, limit)
        if split_at == -1:
            split_at = limit
        chunks.append(remaining[:split_at].strip())
        remaining = remaining[split_at:].strip()
    if remaining:
        chunks.append(remaining)
    return chunks
