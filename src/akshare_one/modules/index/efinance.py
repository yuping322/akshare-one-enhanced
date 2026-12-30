"""Compatibility import for the canonical providers.indices.efinance module."""

import sys

from akshare_one.modules.providers.indices import efinance as _implementation

sys.modules[__name__] = _implementation
