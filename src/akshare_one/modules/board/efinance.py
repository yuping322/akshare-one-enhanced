"""Compatibility import for the canonical providers.sectors.boards.efinance module."""

import sys

from akshare_one.modules.providers.sectors.boards import efinance as _implementation

sys.modules[__name__] = _implementation
