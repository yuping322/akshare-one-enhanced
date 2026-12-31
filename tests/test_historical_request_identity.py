"""Offline regression tests for cache isolation on the public historical API."""

import pandas as pd
import pytest

from akshare_one import get_hist_data
from akshare_one.eastmoney.client import EastMoneyClient
from akshare_one.modules.providers.equities.quotes.historical.sina import SinaHistorical


@pytest.mark.parametrize(
    "code,expected",
    [
        ("600000", "sh600000"),
        ("000001", "sz000001"),
        ("300001", "sz300001"),
        ("920000", "bj920000"),
        ("sh000001", "sh000001"),
        ("SZ000001", "sz000001"),
    ],
)
def test_sina_routes_to_requested_exchange(code, expected, monkeypatch, mock_historical_sina_api):
    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "false")
    monkeypatch.setattr("akshare.stock_zh_b_daily", lambda **kwargs: pytest.fail("unexpected B-share request"))
    get_hist_data(symbol=code, source="sina", start_date="2024-01-01", end_date="2024-01-03")
    mock_historical_sina_api.assert_called_once_with(symbol=expected, start_date="20240101", end_date="20240103")


def test_cache_separates_history_by_exchange_dates_frequency_adjustment_and_provider(monkeypatch):
    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "true")
    calls = []

    def daily(provider, stock):
        calls.append((stock, provider.start_date, provider.end_date, provider.interval, provider.adjust))
        return pd.DataFrame({"timestamp": [pd.Timestamp(provider.start_date)], "close": [len(calls)]})

    def direct(client, **kwargs):
        calls.append(kwargs)
        return {"rc": 0, "data": {"klines": ["2024-01-02,10,11,12,9,100"]}}

    monkeypatch.setattr(SinaHistorical, "_get_daily_plus_data", daily)
    monkeypatch.setattr(EastMoneyClient, "fetch_historical_klines", direct)
    query = dict(symbol="600000", start_date="2024-01-02", end_date="2024-01-05", source="sina")
    first = get_hist_data(**query)
    first.loc[0, "close"] = -1
    assert get_hist_data(**query)["close"].tolist() == [1]
    assert len(calls) == 1
    for n, overrides in enumerate(
        [
            {"symbol": "600001"},
            {"start_date": "2024-01-03"},
            {"end_date": "2024-01-04"},
            {"interval": "week"},
            {"interval_multiplier": 2},
            {"adjust": "qfq"},
        ],
        start=2,
    ):
        assert get_hist_data(**(query | overrides))["close"].tolist() == [n]
    assert get_hist_data(**(query | {"source": "eastmoney_direct"}))["close"].tolist() == [11]
    assert get_hist_data(**query)["close"].tolist() == [1]
    assert len(calls) == 8


def test_current_history_expires_and_never_uses_unqualified_parquet(monkeypatch, mock_historical_sina_api):
    from importlib import import_module

    from akshare_one.cache import get_cache_manager

    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "true")
    manager = get_cache_manager()

    def legacy_access(*args, **kwargs):
        pytest.fail("An unqualified stock_daily row cannot prove the requested source or frequency")

    monkeypatch.setattr(manager.engine, "query", legacy_access)
    monkeypatch.setattr(manager.store, "write", legacy_access)
    now = 1
    monkeypatch.setattr(import_module("akshare_one.modules.core.cache"), "monotonic", lambda: now)

    provider = SinaHistorical(symbol="600123", start_date="20240101", end_date="20991231")
    assert list(provider.get_hist_data(columns=["close"])) == ["close"]
    assert "volume" in provider.get_hist_data()
    assert "volume" in provider.get_hist_data()
    assert mock_historical_sina_api.call_count == 2
    now += 10
    provider.get_hist_data()
    assert mock_historical_sina_api.call_count == 3


@pytest.mark.parametrize("adjust", ["qfq", "hfq"])
def test_adjusted_history_still_fetches_the_requested_adjustment(adjust, monkeypatch, mocker, mock_historical_sina_api):
    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "false")
    adjusted = mocker.patch(
        "akshare.stock_zh_a_daily", autospec=True, return_value=mock_historical_sina_api.return_value
    )
    get_hist_data(symbol="000001", source="sina", start_date="2024-01-01", end_date="2024-01-03", adjust=adjust)
    adjusted.assert_called_once_with(symbol="sz000001", start_date="20240101", end_date="20240103", adjust=adjust)
    mock_historical_sina_api.assert_not_called()


def test_unadjusted_sina_uses_only_the_bar_request(monkeypatch, mocker, mock_historical_sina_api):
    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "false")
    full = mocker.patch("akshare.stock_zh_a_daily", autospec=True)
    raw = mock_historical_sina_api.return_value
    raw["postVol"] = None
    raw["close"] = [10.532, 11.567, 12.0]
    frame = get_hist_data(symbol="600000", source="sina", start_date="2024-01-01", end_date="2024-01-03")
    assert frame["close"].tolist() == [10.53, 11.57, 12.0]
    assert frame["volume"].tolist() == raw["volume"].tolist()
    assert "postVol" not in frame
    full.assert_not_called()
    mock_historical_sina_api.assert_called_once_with(symbol="sh600000", start_date="20240101", end_date="20240103")
