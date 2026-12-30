"""Compatibility import for the canonical providers.indices.lixinger module."""

import sys

from akshare_one.modules.providers.indices import lixinger as _implementation

sys.modules[__name__] = _implementation
