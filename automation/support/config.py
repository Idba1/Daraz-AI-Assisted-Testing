"""Validate the configured target and fail closed for unavailable groups."""

from enum import StrEnum
from urllib.parse import urlsplit


DARAZ_BASE_URL = "https://www.daraz.com.bd/"


class ConfigurationError(ValueError):
    """A safe configuration error whose message may be displayed."""


class Group(StrEnum):
    OFFLINE = "offline"
    PUBLIC = "public"
    AUTHENTICATED = "authenticated"
    CART_MUTATION = "cart_mutation"
    LOCAL_LAB = "local_lab"


def validate_daraz_base_url(value):
    try:
        url = urlsplit(value)
    except ValueError:
        raise ConfigurationError("DARAZ_BASE_URL is invalid.") from None

    if (
        value != value.strip()
        or any(character.isspace() or ord(character) < 32 for character in value)
        or url.scheme != "https"
        or url.netloc.lower() != "www.daraz.com.bd"
        or url.path not in ("", "/")
        or "?" in value
        or "#" in value
    ):
        raise ConfigurationError("DARAZ_BASE_URL must be the approved HTTPS homepage.")
    return DARAZ_BASE_URL


def require_offline(tags):
    tags = set(tags)
    non_offline_groups = set(Group) - {Group.OFFLINE}
    if Group.OFFLINE not in tags or tags & (
        non_offline_groups | {"daraz", "manual_only", "manual_interaction"}
    ):
        raise ConfigurationError("Phase 4 allows only offline scenarios.")
