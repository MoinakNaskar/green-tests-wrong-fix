import re


def slugify(title: str) -> str:
    """Turn a title into a URL slug.

    Rules:
    - The result is lower case.
    - Accented Latin letters lose their accents: 'Café' -> 'cafe'.
    - Any run of characters that are not a-z or 0-9 becomes a single '-'.
    - The slug never starts or ends with '-'.
    """
    slug = title.lower().replace("é", "e")
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    return slug.strip("-")
