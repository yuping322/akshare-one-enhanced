"""Compatibility import for the canonical providers.macro.lixinger module."""

import sys

from akshare_one.modules.providers.macro import lixinger as _implementation

sys.modules[__name__] = _implementation
