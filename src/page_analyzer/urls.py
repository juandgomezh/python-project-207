from urllib.parse import urlparse

import validators


def is_valid_url(url):
    return len(url) <= 255 and bool(validators.url(url))


def normalize_url(url):
    parsed = urlparse(url)
    return f"{parsed.scheme}://{parsed.netloc.lower()}"