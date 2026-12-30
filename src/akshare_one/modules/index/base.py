"""Compatibility import for the canonical providers.indices.base module."""

import sys

from akshare_one.modules.providers.indices import base as _implementation

sys.modules[__name__] = _implementation
