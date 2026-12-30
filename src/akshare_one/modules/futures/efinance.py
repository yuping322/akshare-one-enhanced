"""Compatibility import for the canonical providers.derivatives.futures.efinance module."""

import sys

from akshare_one.modules.providers.derivatives.futures import efinance as _implementation

sys.modules[__name__] = _implementation
