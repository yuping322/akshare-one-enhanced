"""Compatibility import for the canonical providers.news.base module."""

import sys

from akshare_one.modules.providers.news import base as _implementation

sys.modules[__name__] = _implementation
