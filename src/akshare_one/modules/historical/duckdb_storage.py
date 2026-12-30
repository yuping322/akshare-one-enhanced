"""Compatibility import for the canonical providers.equities.quotes.historical.duckdb_storage module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import duckdb_storage as _implementation

sys.modules[__name__] = _implementation
