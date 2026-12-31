from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class EastMoneyClient:
    """
    A client for interacting directly with EastMoney's data APIs.
    This class handles session management, request signing, and API calls.
    """

    def __init__(self) -> None:
        self.session = requests.Session()
        # Retry idempotent, transient provider errors only, with a bounded connect/read timeout.
        retries = Retry(
            total=2,
            allowed_methods=frozenset({"GET"}),
            backoff_factor=0.4,
            status_forcelist=(502, 503, 504),
            respect_retry_after_header=False,
            raise_on_status=False,
        )
        self.session.mount("https://", HTTPAdapter(max_retries=retries))
        self.session.headers.update(
            {
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Referer": "https://quote.eastmoney.com/",
            }
        )

    def _get_security_id(self, symbol: str) -> str:
        """
        Converts a stock symbol to EastMoney's internal secid format.
        e.g., '600519' -> '1.600519', '000001' -> '0.000001'
        """
        symbol = symbol.upper()
        if symbol.startswith("SZ"):
            market = "0"
            code = symbol[2:]
        elif symbol.startswith("SH"):
            market = "1"
            code = symbol[2:]
        elif symbol.startswith("HK"):
            market = "116"
            code = symbol[2:]
        elif len(symbol) == 6:
            if symbol.startswith(("000", "001", "002", "003", "300", "200")):
                market = "0"
            elif symbol.startswith(("600", "601", "603", "605", "688", "900", "5", "6")):
                market = "1"
            else:
                market = "0"  # Default to SZ for ambiguity
            code = symbol
        elif len(symbol) == 5:  # HK Market
            market = "116"
            code = symbol
        else:
            market = "0"
            code = symbol
        return f"{market}.{code}"

    def fetch_historical_klines(
        self, symbol: str, klt: str, fqt: str, start_date: str, end_date: str
    ) -> dict[str, Any]:
        """
        Fetches historical K-line (candlestick) data.
        """
        url = "https://push2his.eastmoney.com/api/qt/stock/kline/get"
        secid = self._get_security_id(symbol)
        params = {
            "fields1": "f1,f2,f3,f4,f5,f6",
            "fields2": "f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61",
            "klt": klt,
            "fqt": fqt,
            "secid": secid,
            "beg": start_date,
            "end": end_date,
        }
        response = self.session.get(url, params=params, timeout=(3, 5))
        response.raise_for_status()
        return response.json()

    def fetch_realtime_quote(self, symbol: str) -> dict[str, Any]:
        """
        Fetches real-time quote data for a single stock.
        """
        secid = self._get_security_id(symbol)
        params = {
            "fields": "f43,f57,f58,f86,f169,f170,f46,f60,f44,f47,f45,f48",
            "secid": secid,
            "fltt": "2",
            "invt": "2",
        }
        try:
            response = self.session.get("https://push2.eastmoney.com/api/qt/stock/get", params=params, timeout=(3, 5))
            response.raise_for_status()
        except (requests.ConnectionError, requests.Timeout, requests.HTTPError) as error:
            if isinstance(error, requests.HTTPError) and (error.response is None or error.response.status_code < 500):
                raise
            # The list feed is also Eastmoney, with the same trade units and timestamp.
            return self._fetch_list_quote(secid)
        return response.json()

    def _fetch_list_quote(self, secid: str) -> dict[str, Any]:
        fields = {
            "f2": "f43",
            "f3": "f170",
            "f4": "f169",
            "f5": "f47",
            "f6": "f48",
            "f12": "f57",
            "f13": "f13",
            "f14": "f58",
            "f15": "f44",
            "f16": "f45",
            "f17": "f46",
            "f18": "f60",
            "f124": "f86",
        }
        response = self.session.get(
            "https://push2.eastmoney.com/api/qt/ulist.np/get",
            params={"secids": secid, "fltt": "2", "invt": "2", "fields": ",".join(fields)},
            timeout=(3, 5),
        )
        response.raise_for_status()
        payload = response.json()
        records = (payload.get("data") or {}).get("diff")
        if payload.get("rc") != 0 or not isinstance(records, list) or len(records) != 1:
            raise ValueError("Expected exactly one Eastmoney quote")
        row = records[0]
        if f"{row.get('f13')}.{row.get('f12')}" != secid:
            raise ValueError("Mismatched Eastmoney quote market or symbol")
        return {"rc": 0, "data": {target: row.get(field) for field, target in fields.items()}}

    def fetch_daily_fund_flow(self, symbol: str) -> list[str]:
        """Fetch the per-stock Eastmoney day history, never a cross-stock ranking."""
        secid = self._get_security_id(symbol)
        response = self.session.get(
            "https://push2his.eastmoney.com/api/qt/stock/fflow/daykline/get",
            params={
                "lmt": "0",
                "klt": "101",
                "secid": secid,
                "fields1": "f1,f2,f3,f7",
                "fields2": ",".join(f"f{i}" for i in range(51, 66)),
            },
            timeout=(3, 5),
        )
        response.raise_for_status()
        payload = response.json()
        data = payload.get("data") or {}
        if payload.get("rc") != 0 or f"{data.get('market')}.{data.get('code')}" != secid:
            raise ValueError("Missing or mismatched Eastmoney fund flow history")
        if not data.get("klines"):
            raise ValueError("Empty Eastmoney fund flow history")
        return data["klines"]
