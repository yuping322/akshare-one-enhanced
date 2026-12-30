"""Regression tests using the security-level schemas in AkShare 1.18.19."""

from unittest.mock import Mock

import akshare as ak
import pandas as pd
import pytest

from akshare_one.modules.providers.equities.capital.margin.eastmoney import EastmoneyMarginProvider


def test_eligibility_is_not_a_balance_or_market_summary(monkeypatch):
    info = pd.DataFrame({"证券代码": ["000001"], "证券简称": ["甲"], "融资标的": ["是"]})
    sh = pd.DataFrame(
        {
            "信用交易日期": [20240131],
            "标的证券代码": ["600000"],
            "标的证券简称": ["乙"],
            "融资余额": [500],
            "融资买入额": [80],
            "融券余量": [55],
            "融券卖出量": [3],
        }
    )
    sz = pd.DataFrame(
        {
            "证券代码": ["000001"],
            "证券简称": ["甲"],
            "融资余额": [200],
            "融资买入额": [30],
            "融券余额": [15],
            "融券卖出量": [5],
            "融资融券余额": [215],
        }
    )
    monkeypatch.setattr(ak, "stock_margin_underlying_info_szse", Mock(return_value=info))
    monkeypatch.setattr(ak, "stock_margin_detail_sse", Mock(return_value=sh))
    monkeypatch.setattr(ak, "stock_margin_detail_szse", Mock(return_value=sz))
    result = EastmoneyMarginProvider().get_margin_data(None, "2024-01-01", "2024-01-31")
    assert result["symbol"].tolist() == ["600000", "000001"]
    assert result["date"].tolist() == ["2024-01-31", "2024-01-31"]
    assert result["margin_buy"].tolist() == [80, 30]
    assert pd.isna(result.loc[0, "short_balance"]) and pd.isna(result.loc[0, "total_balance"])
    assert result.loc[1, "total_balance"] == 215
    ak.stock_margin_detail_sse.assert_called_once_with(date="20240131")
    ak.stock_margin_detail_szse.assert_called_once_with(date="20240131")


def test_shenzhen_detail_is_filtered_by_security(monkeypatch):
    frame = pd.DataFrame({"证券代码": [1, 2], "证券简称": ["甲", "乙"], "融资余额": [30, 50]})
    monkeypatch.setattr(ak, "stock_margin_detail_szse", Mock(return_value=frame))
    result = EastmoneyMarginProvider().get_margin_data("000002", "2024-01-01", "2024-01-31")
    assert result["symbol"].tolist() == ["000002"]
    assert result["name"].tolist() == ["乙"]
    assert result["margin_balance"].tolist() == [50]


def test_market_totals_cannot_be_relabelled_as_a_stock(monkeypatch):
    frame = pd.DataFrame({"信用交易日期": ["20240131"], "融资余额": [500], "融资融券余额": [525]})
    monkeypatch.setattr(ak, "stock_margin_detail_sse", Mock(return_value=frame))
    with pytest.raises(RuntimeError, match="security-level"):
        EastmoneyMarginProvider().get_margin_data("600000", "2024-01-01", "2024-01-31")
