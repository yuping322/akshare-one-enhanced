"""Numeric Huazheng scores published by Sina's ESG centre, not combined letter grades."""

import time
from functools import lru_cache

import pandas as pd
import requests

_URL = "https://global.finance.sina.com.cn/api/openapi.php/EsgService.getHzEsgStocks"


def _page(session: requests.Session, number: int) -> dict:
    for attempt in range(2):
        try:
            response = session.get(_URL, params={"p": number, "num": 100}, timeout=(4, 10))
            response.raise_for_status()
            return response.json()["result"]["data"]
        except (
            requests.ConnectionError,
            requests.Timeout,
            requests.exceptions.JSONDecodeError,
            requests.HTTPError,
        ) as exc:
            if attempt or (isinstance(exc, requests.HTTPError) and exc.response.status_code < 500):
                raise
            time.sleep(1)
    raise RuntimeError("Could not fetch the Huazheng report")


@lru_cache(maxsize=1)
def _load_report(cache_period: int) -> pd.DataFrame:
    # The same report serves the rating and ranking requests. Only cache complete downloads.
    rows = []
    total = None
    with requests.Session() as session:
        session.headers.update({"Referer": "https://finance.sina.com.cn/esg/grade.shtml"})
        page = 1
        while total is None or len(rows) < total:
            payload = _page(session, page)
            if total is None:
                total = int(payload["total"])
            records = payload["data"]
            if not records or int(payload["total"]) != total or len(rows) + len(records) > total:
                raise ValueError("Incomplete or inconsistent Huazheng report")
            rows.extend(records)
            page += 1
    return normalize_report(pd.DataFrame(rows))


def normalize_report(raw: pd.DataFrame) -> pd.DataFrame:
    """Keep A-share identifiers and the published rating and availability dates."""
    cn = raw.loc[raw["market"].eq("cn")].copy()
    codes = cn["symbol"].str.extract(r"^(\d{6})\.(?:SH|SZ|BJ)$", expand=False)
    if cn.empty or codes.isna().any() or codes.duplicated().any():
        raise ValueError("Missing or duplicate Huazheng A-share identifiers")
    report = pd.DataFrame({"股票代码": codes, "股票简称": cn["name"], "评级机构": "华证指数"})
    for field, label in (("esg_score", "ESG评分"), ("e_score", "E评分"), ("s_score", "S评分"), ("g_score", "G评分")):
        report[label] = pd.to_numeric(cn[field].replace("-", None), errors="raise")
    report["评级日期"] = pd.to_datetime(cn["date"]).dt.strftime("%Y-%m-%d")
    report["发布日期"] = pd.to_datetime(cn["created_time"]).dt.strftime("%Y-%m-%d")
    if report[["评级日期", "发布日期"]].isna().any().any() or report["ESG评分"].isna().all():
        raise ValueError("Missing Huazheng report dates or scores")
    return report.reset_index(drop=True)


def fetch_report() -> pd.DataFrame:
    return _load_report(int(time.monotonic() // 600)).copy()
