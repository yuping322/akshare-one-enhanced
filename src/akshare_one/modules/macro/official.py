"""Compatibility import for the canonical providers.macro.official module."""

import sys

from akshare_one.modules.providers.macro import official as _implementation

sys.modules[__name__] = _implementation
