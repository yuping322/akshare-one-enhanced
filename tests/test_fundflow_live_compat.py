"""Individual fund flow must remain a per-stock history after a transport failure."""

from http.client import RemoteDisconnected
from unittest.mock import patch

import pytest
import requests

from akshare_one.modules.fundflow.eastmoney import EastmoneyFundFlowProvider


def gateway_error():
    response = requests.Response()
    response.status_code = 502
    return requests.HTTPError("502 Bad Gateway", response=response)


@pytest.mark.parametrize("disconnect", [RemoteDisconnected("throttled"), ConnectionResetError("reset")])
def test_disconnect_stops_without_another_request(disconnect):
    failure = requests.ConnectionError("Connection aborted", disconnect)
    with (
        patch("akshare.stock_individual_fund_flow", autospec=True, side_effect=failure) as history,
        patch("akshare_one.eastmoney.client.EastMoneyClient.fetch_daily_fund_flow") as direct,
        pytest.raises(RuntimeError, match="Connection aborted") as error,
    ):
        EastmoneyFundFlowProvider().get_stock_fund_flow("600000", "2024-01-01", "2024-01-03")
    assert error.value.__cause__ is failure
    history.assert_called_once_with(stock="600000", market="sh")
    direct.assert_not_called()


def test_gateway_failure_recovers_the_same_history_and_filters_dates():
    daily = [
        "2024-01-02,100,1,2,3,4,5,6,7,8,9,12.1,0.3,0,0",
        "2024-01-03,-20,1,2,3,4,5,6,7,8,9,12.0,-0.1,0,0",
    ]
    with (
        patch("akshare.stock_individual_fund_flow", autospec=True, side_effect=gateway_error()) as history,
        patch("akshare_one.eastmoney.client.EastMoneyClient.fetch_daily_fund_flow", return_value=daily) as direct,
        patch("akshare.stock_fund_flow_individual") as ranking,
    ):
        result = EastmoneyFundFlowProvider().get_stock_fund_flow("600000", "2024-01-03", "2024-01-03")
    history.assert_called_once_with(stock="600000", market="sh")
    direct.assert_called_once_with("600000")
    ranking.assert_not_called()
    assert result["date"].tolist() == ["2024-01-03"]
    assert result["symbol"].tolist() == ["600000"]
    assert result["main_net_inflow"].tolist() == [-20]


@pytest.mark.parametrize("retry", [requests.Timeout("timeout"), []], ids=["timeout", "empty"])
def test_unavailable_history_preserves_original_error(retry):
    failure = gateway_error()
    with (
        patch("akshare.stock_individual_fund_flow", autospec=True, side_effect=failure) as history,
        patch("akshare_one.eastmoney.client.EastMoneyClient.fetch_daily_fund_flow", side_effect=[retry]) as direct,
        patch("akshare.stock_fund_flow_individual") as ranking,
        pytest.raises(RuntimeError, match="502 Bad Gateway") as error,
    ):
        EastmoneyFundFlowProvider().get_stock_fund_flow("000001", "2024-01-01", "2024-01-31")
    assert error.value.__cause__ is failure
    history.assert_called_once_with(stock="000001", market="sz")
    direct.assert_called_once_with("000001")
    ranking.assert_not_called()


def test_non_transport_error_is_not_retried_or_converted_to_empty_history():
    malformed = ValueError("invalid history response")
    with (
        patch("akshare.stock_individual_fund_flow", autospec=True, side_effect=malformed) as history,
        patch("akshare.stock_fund_flow_individual") as ranking,
        pytest.raises(RuntimeError, match="invalid history response") as error,
    ):
        EastmoneyFundFlowProvider().get_stock_fund_flow("600000", "2024-01-01", "2024-01-31")
    assert error.value.__cause__ is malformed
    history.assert_called_once_with(stock="600000", market="sh")
    ranking.assert_not_called()


def test_same_history_is_filtered_per_call_and_expires_in_ten_seconds(monkeypatch):
    from importlib import import_module

    from akshare_one.modules.core.cache import clear_cache

    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "true")
    provider = EastmoneyFundFlowProvider()
    raw = provider._parse_daily_fund_flow(
        [
            "2024-01-02,100,1,2,3,4,5,6,7,8,9,12.1,0.3,0,0",
            "2024-01-03,-20,1,2,3,4,5,6,7,8,9,12.0,-0.1,0,0",
        ]
    )
    now = 1
    monkeypatch.setattr(import_module(provider.__module__), "monotonic", lambda: now)

    with patch("akshare.stock_individual_fund_flow", autospec=True, return_value=raw) as history:
        first = provider.get_stock_fund_flow("600000", "2024-01-02", "2024-01-02", columns=["main_net_inflow"])
        assert first["main_net_inflow"].tolist() == [100]
        first.iloc[0, 0] = 0
        both = EastmoneyFundFlowProvider().get_stock_fund_flow("600000", "2024-01-02", "2024-01-03")
        assert both["main_net_inflow"].tolist() == [100, -20]
        assert both["symbol"].tolist() == ["600000", "600000"]
        history.assert_called_once_with(stock="600000", market="sh")

        other = provider.get_stock_fund_flow("000001", "2024-01-02", "2024-01-03")
        assert other["symbol"].tolist() == ["000001", "000001"]
        history.assert_called_with(stock="000001", market="sz")

        now += 10
        provider.get_stock_fund_flow("600000", "2024-01-02", "2024-01-03")
        assert history.call_count == 3
        clear_cache("fundflow")
        provider.get_stock_fund_flow("600000", "2024-01-02", "2024-01-03")
        assert history.call_count == 4
        monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "false")
        provider.get_stock_fund_flow("600000", "2024-01-02", "2024-01-03")
        assert history.call_count == 5


def test_empty_history_does_not_poison_next_request(monkeypatch):
    import pandas as pd

    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "yes")
    provider = EastmoneyFundFlowProvider()
    raw = provider._parse_daily_fund_flow(["2024-01-02,100,1,2,3,4,5,6,7,8,9,12.1,0.3,0,0"])
    with patch("akshare.stock_individual_fund_flow", autospec=True, side_effect=[pd.DataFrame(), raw]) as history:
        assert provider.get_stock_fund_flow("600000", "2024-01-02", "2024-01-03").empty
        assert not provider.get_stock_fund_flow("600000", "2024-01-02", "2024-01-03").empty
        assert history.call_count == 2
