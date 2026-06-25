import re


def slugify(text):
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def truncate(text, length):
    if len(text) <= length:
        return text
    return text[:length].rstrip() + "..."
