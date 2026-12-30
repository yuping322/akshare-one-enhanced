"""Compatibility import for the canonical providers.derivatives.options.base module."""

import sys

from akshare_one.modules.providers.derivatives.options import base as _implementation

sys.modules[__name__] = _implementation
