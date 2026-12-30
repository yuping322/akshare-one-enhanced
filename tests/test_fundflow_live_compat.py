"""Individual fund flow must remain a per-stock history after a transport failure."""

from http.client import RemoteDisconnected
from unittest.mock import call, patch

import pandas as pd
import pytest
import requests

from akshare_one.modules.fundflow.eastmoney import EastmoneyFundFlowProvider


def test_disconnect_retries_the_same_history_and_filters_dates():
    daily = pd.DataFrame({"日期": ["2024-01-02", "2024-01-03"], "主力净流入-净额": [100, -20], "收盘价": [12.1, 12.0]})
    disconnect = requests.ConnectionError("Connection aborted", RemoteDisconnected("Remote end closed connection"))
    with (
        patch("akshare.stock_individual_fund_flow", autospec=True, side_effect=[disconnect, daily]) as history,
        patch("akshare.stock_fund_flow_individual") as ranking,
    ):
        result = EastmoneyFundFlowProvider().get_stock_fund_flow("600000", "2024-01-03", "2024-01-03")
    assert history.call_args_list == [call(stock="600000", market="sh")] * 2
    ranking.assert_not_called()
    assert result["date"].tolist() == ["2024-01-03"]
    assert result["symbol"].tolist() == ["600000"]
    assert result["main_net_inflow"].tolist() == [-20]


@pytest.mark.parametrize("retry", [requests.Timeout("timeout"), pd.DataFrame()], ids=["timeout", "empty"])
def test_unavailable_history_preserves_original_error(retry):
    disconnect = requests.ConnectionError("Remote end closed connection")
    with (
        patch("akshare.stock_individual_fund_flow", autospec=True, side_effect=[disconnect, retry]) as history,
        patch("akshare.stock_fund_flow_individual") as ranking,
        pytest.raises(RuntimeError, match="Remote end closed connection") as error,
    ):
        EastmoneyFundFlowProvider().get_stock_fund_flow("000001", "2024-01-01", "2024-01-31")
    assert error.value.__cause__ is disconnect
    assert history.call_args_list == [call(stock="000001", market="sz")] * 2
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
