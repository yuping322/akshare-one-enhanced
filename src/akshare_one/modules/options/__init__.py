"""
Deprecated: This module has been moved.
"""

import warnings

warnings.warn(
    "Import from 'akshare_one.modules.options' is deprecated. Use 'akshare_one.modules.providers.derivatives.options' instead.",
    DeprecationWarning,
    stacklevel=2,
)
import pandas as pd

from akshare_one.modules.providers.derivatives.options import *
from akshare_one.modules.providers.derivatives.options import OptionsDataFactory
from akshare_one.modules.providers.derivatives.options import __all__ as _provider_exports

from ..base import ColumnsType, FilterType, SourceType
from ..factory_base import api_endpoint


@api_endpoint(OptionsDataFactory)
def get_options_chain(
    underlying_symbol: str,
    source: SourceType = None,
    columns: ColumnsType = None,
    row_filter: FilterType = None,
) -> pd.DataFrame:
    """
    Get options chain for an underlying asset.

    Args:
        underlying_symbol: Underlying asset symbol
    """
    pass


@api_endpoint(OptionsDataFactory)
def get_options_realtime(
    symbol: str,
    source: SourceType = None,
    columns: ColumnsType = None,
    row_filter: FilterType = None,
) -> pd.DataFrame:
    """
    Get realtime options quote.

    Args:
        symbol: Option symbol
    """
    pass


@api_endpoint(OptionsDataFactory)
def get_options_expirations(
    underlying_symbol: str,
    source: SourceType = None,
    columns: ColumnsType = None,
    row_filter: FilterType = None,
) -> pd.DataFrame:
    """
    Get available expiration dates for options.

    Args:
        underlying_symbol: Underlying asset symbol
    """
    pass


@api_endpoint(OptionsDataFactory)
def get_options_history(
    symbol: str,
    start_date: str = "1970-01-01",
    end_date: str = "2030-12-31",
    source: SourceType = None,
    columns: ColumnsType = None,
    row_filter: FilterType = None,
) -> pd.DataFrame:
    """
    Get historical options quote.

    Args:
        symbol: Option symbol
        start_date: Start date
        end_date: End date
    """
    pass


__all__ = [
    *_provider_exports,
    "get_options_chain",
    "get_options_realtime",
    "get_options_expirations",
    "get_options_history",
    "OptionsDataFactory",
]
