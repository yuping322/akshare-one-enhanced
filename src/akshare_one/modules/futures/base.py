"""Compatibility import for the canonical providers.derivatives.futures.base module."""

import sys

from akshare_one.modules.providers.derivatives.futures import base as _implementation

sys.modules[__name__] = _implementation
