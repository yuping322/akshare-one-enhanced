"""Compatibility import for the canonical providers.macro.sina module."""

import sys

from akshare_one.modules.providers.macro import sina as _implementation

sys.modules[__name__] = _implementation
