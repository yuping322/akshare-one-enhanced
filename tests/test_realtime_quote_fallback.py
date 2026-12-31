"""Only recover a single equity quote from the same provider, with a real timestamp."""

from unittest.mock import Mock

import akshare
import pandas as pd
import pytest
import requests

from akshare_one.eastmoney.client import EastMoneyClient
from akshare_one.modules.providers.equities.quotes.realtime.eastmoney import EastmoneyRealtimeProvider


@pytest.fixture
def unavailable_market(monkeypatch):
    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "false")
    monkeypatch.setattr(akshare, "stock_zh_a_spot_em", Mock(side_effect=requests.ConnectionError("disconnected")))
    quote = Mock(
        return_value={"rc": 0, "data": {"f57": "600000", "f43": 11.75, "f47": 40, "f48": 47000, "f86": 1735700400}}
    )
    monkeypatch.setattr(EastMoneyClient, "fetch_realtime_quote", quote)
    return quote


def test_disconnected_market_preserves_source_time_and_fields(unavailable_market):
    df = EastmoneyRealtimeProvider(symbol="600000").get_current_data()
    unavailable_market.assert_called_once_with("600000")
    assert df.loc[0, "symbol"] == "600000"
    assert df.loc[0, "timestamp"] == pd.Timestamp(1735700400, unit="s", tz="UTC")
    assert df.loc[0, ["price", "volume", "amount"]].tolist() == [11.75, 40, 47000]


def test_market_wide_failure_is_not_replaced_by_one_quote(unavailable_market):
    with pytest.raises(requests.ConnectionError, match="disconnected"):
        EastmoneyRealtimeProvider().get_current_data()
    unavailable_market.assert_not_called()


@pytest.mark.parametrize(
    "data", [None, {"f57": "000001", "f86": 1735700400}, {"f57": "600000"}, {"f57": "600000", "f86": 1735700400}]
)
def test_no_relabelled_or_undated_quote(unavailable_market, data):
    unavailable_market.return_value = {"rc": 0, "data": data}
    with pytest.raises(ValueError, match="Eastmoney quote"):
        EastmoneyRealtimeProvider(symbol="600000").get_current_data()


def test_gateway_retries_are_bounded_and_stop_on_throttling():
    client = EastMoneyClient()
    responses = []
    for status in (502, 429):
        response = requests.Response()
        response.status_code = status
        responses.append(response)
    client.session.get = Mock(side_effect=responses)
    with pytest.raises(requests.HTTPError, match="429"):
        client.fetch_realtime_quote("600000")
    assert client.session.get.call_count == 2
    assert [call.kwargs["params"]["secid"] for call in client.session.get.call_args_list] == ["1.600000"] * 2


def test_single_quote_disconnect_does_not_retry():
    client = EastMoneyClient()
    client.session.get = Mock(side_effect=requests.ConnectionError("disconnected"))
    with pytest.raises(requests.ConnectionError, match="disconnected"):
        client.fetch_realtime_quote("600000")
    assert client.session.get.call_count == 1
