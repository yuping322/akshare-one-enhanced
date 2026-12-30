"""Compatibility import for the canonical providers.equities.capital.fundflow.efinance module."""

import sys

from akshare_one.modules.providers.equities.capital.fundflow import efinance as _implementation

sys.modules[__name__] = _implementation
