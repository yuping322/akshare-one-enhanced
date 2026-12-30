"""Compatibility import for the canonical providers.sentiment.base module."""

import sys

from akshare_one.modules.providers.sentiment import base as _implementation

sys.modules[__name__] = _implementation
