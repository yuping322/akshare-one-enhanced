"""Compatibility import for the canonical providers.derivatives.options.sina module."""

import sys

from akshare_one.modules.providers.derivatives.options import sina as _implementation

sys.modules[__name__] = _implementation
