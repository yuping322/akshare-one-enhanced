"""Compatibility import for the canonical providers.sectors.boards.base module."""

import sys

from akshare_one.modules.providers.sectors.boards import base as _implementation

sys.modules[__name__] = _implementation
