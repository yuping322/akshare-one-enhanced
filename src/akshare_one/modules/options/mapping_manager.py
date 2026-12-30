"""Compatibility import for the canonical providers.derivatives.options.mapping_manager module."""

import sys

from akshare_one.modules.providers.derivatives.options import mapping_manager as _implementation

sys.modules[__name__] = _implementation
