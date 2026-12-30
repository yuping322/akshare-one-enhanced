"""Compatibility import for the canonical providers.indices.sina module."""

import sys

from akshare_one.modules.providers.indices import sina as _implementation

sys.modules[__name__] = _implementation
