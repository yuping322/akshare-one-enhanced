"""Compatibility import for the canonical providers.equities.capital.fundflow.base module."""

import sys

from akshare_one.modules.providers.equities.capital.fundflow import base as _implementation

sys.modules[__name__] = _implementation
