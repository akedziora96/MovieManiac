import uuid

from django.utils.text import slugify
from uuid_utils import uuid7 as _uuid7


def generate_uuid7() -> uuid.UUID:
    return uuid.UUID(str(_uuid7()))


def generate_slug(title: str, id: uuid.UUID) -> str:
    base = slugify(title, allow_unicode=True)[:50]
    short_id = str(id)[:8]
    return f"{base}-{short_id}"