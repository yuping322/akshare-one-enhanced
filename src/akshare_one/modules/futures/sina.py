"""Compatibility import for the canonical providers.derivatives.futures.sina module."""

import sys

from akshare_one.modules.providers.derivatives.futures import sina as _implementation

sys.modules[__name__] = _implementation
