"""Compatibility import for the canonical providers.news.sina module."""

import sys

from akshare_one.modules.providers.news import sina as _implementation

sys.modules[__name__] = _implementation
