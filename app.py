"""Flask API for Yahoo Finance company, stock, historical, and analytical endpoints."""
from __future__ import annotations

from datetime import datetime
from typing import Any

import numpy as np
import pandas as pd
import yfinance as yf
from flask import Flask, jsonify, request

app = Flask(__name__)


def _err(message: str, status: int = 400):
    return jsonify({"status": "error", "message": message}), status


def _ok(data: Any):
    return jsonify({"status": "success", "data": data}), 200


def _get_ticker(symbol: str) -> yf.Ticker:
    symbol = (symbol or "").strip().upper()
    if not symbol:
        raise ValueError("Symbol is required")
    return yf.Ticker(symbol)


# ---------------------------------------------------------------------------
# 1. Company Information Endpoint
# ---------------------------------------------------------------------------
@app.route("/api/company/<symbol>", methods=["GET"])
def company_info(symbol: str):
    try:
        ticker = _get_ticker(symbol)
        info = ticker.info or {}
        if not info or info.get("regularMarketPrice") is None and not info.get("longName"):
            return _err(f"No company information found for symbol '{symbol}'", 404)

        officers = [
            {"name": o.get("name"), "title": o.get("title")}
            for o in (info.get("companyOfficers") or [])
            if o.get("name")
        ]

        payload = {
            "symbol": symbol.upper(),
            "longName": info.get("longName") or info.get("shortName"),
            "businessSummary": info.get("longBusinessSummary"),
            "industry": info.get("industry"),
            "sector": info.get("sector"),
            "website": info.get("website"),
            "country": info.get("country"),
            "fullTimeEmployees": info.get("fullTimeEmployees"),
            "keyOfficers": officers,
        }
        return _ok(payload)
    except ValueError as e:
        return _err(str(e), 400)
    except Exception as e:
        return _err(f"Failed to fetch company info: {e}", 500)


# ---------------------------------------------------------------------------
# 2. Stock Market Data Endpoint
# ---------------------------------------------------------------------------
@app.route("/api/stock/<symbol>", methods=["GET"])
def stock_data(symbol: str):
    try:
        ticker = _get_ticker(symbol)
        info = ticker.info or {}
        price = info.get("regularMarketPrice") or info.get("currentPrice")
        if price is None:
            return _err(f"No stock data found for symbol '{symbol}'", 404)

        prev = info.get("regularMarketPreviousClose") or info.get("previousClose")
        change = (price - prev) if (price is not None and prev) else None
        pct = (change / prev * 100) if (change is not None and prev) else None

        payload = {
            "symbol": symbol.upper(),
            "marketState": info.get("marketState"),
            "currency": info.get("currency"),
            "exchange": info.get("exchange"),
            "currentPrice": price,
            "previousClose": prev,
            "open": info.get("regularMarketOpen") or info.get("open"),
            "dayHigh": info.get("regularMarketDayHigh") or info.get("dayHigh"),
            "dayLow": info.get("regularMarketDayLow") or info.get("dayLow"),
            "volume": info.get("regularMarketVolume") or info.get("volume"),
            "marketCap": info.get("marketCap"),
            "fiftyTwoWeekHigh": info.get("fiftyTwoWeekHigh"),
            "fiftyTwoWeekLow": info.get("fiftyTwoWeekLow"),
            "priceChange": round(change, 4) if change is not None else None,
            "percentChange": round(pct, 4) if pct is not None else None,
        }
        return _ok(payload)
    except ValueError as e:
        return _err(str(e), 400)
    except Exception as e:
        return _err(f"Failed to fetch stock data: {e}", 500)


# ---------------------------------------------------------------------------
# 3. Historical Market Data Endpoint
# ---------------------------------------------------------------------------
@app.route("/api/historical", methods=["POST"])
def historical_data():
    try:
        body = request.get_json(silent=True) or {}
        symbol = body.get("symbol")
        start = body.get("start_date")
        end = body.get("end_date")
        interval = body.get("interval", "1d")

        if not symbol:
            return _err("Field 'symbol' is required")
        if not start or not end:
            return _err("Fields 'start_date' and 'end_date' are required (YYYY-MM-DD)")
        try:
            start_dt = datetime.strptime(start, "%Y-%m-%d")
            end_dt = datetime.strptime(end, "%Y-%m-%d")
        except ValueError:
            return _err("Dates must be in YYYY-MM-DD format")
        if start_dt >= end_dt:
            return _err("'start_date' must be before 'end_date'")

        ticker = _get_ticker(symbol)
        hist = ticker.history(start=start, end=end, interval=interval, auto_adjust=False)
        if hist.empty:
            return _err(f"No historical data for '{symbol}' in given range", 404)

        hist = hist.reset_index()
        date_col = "Date" if "Date" in hist.columns else "Datetime"
        hist[date_col] = hist[date_col].dt.strftime("%Y-%m-%d")
        records = hist.replace({np.nan: None}).to_dict(orient="records")

        return _ok({
            "symbol": symbol.upper(),
            "start_date": start,
            "end_date": end,
            "interval": interval,
            "count": len(records),
            "records": records,
        })
    except ValueError as e:
        return _err(str(e), 400)
    except Exception as e:
        return _err(f"Failed to fetch historical data: {e}", 500)


# ---------------------------------------------------------------------------
# 4. Analytical Insights Endpoint
# ---------------------------------------------------------------------------
@app.route("/api/analyze", methods=["POST"])
def analyze():
    try:
        body = request.get_json(silent=True) or {}
        symbol = body.get("symbol")
        start = body.get("start_date")
        end = body.get("end_date")

        if not symbol or not start or not end:
            return _err("Fields 'symbol', 'start_date', 'end_date' are required")

        ticker = _get_ticker(symbol)
        df = ticker.history(start=start, end=end, auto_adjust=False)
        if df.empty:
            return _err(f"No data to analyze for '{symbol}' in given range", 404)

        close = df["Close"].dropna()
        returns = close.pct_change().dropna()

        first, last = float(close.iloc[0]), float(close.iloc[-1])
        total_return_pct = (last / first - 1.0) * 100
        days = max((close.index[-1] - close.index[0]).days, 1)
        annualized_return = ((last / first) ** (365.0 / days) - 1.0) * 100

        volatility_daily = float(returns.std()) * 100
        volatility_annual = float(returns.std() * np.sqrt(252)) * 100

        # Max drawdown
        running_max = close.cummax()
        drawdown = (close - running_max) / running_max
        max_dd = float(drawdown.min()) * 100

        # Moving averages
        ma_50 = float(close.rolling(50).mean().iloc[-1]) if len(close) >= 50 else None
        ma_200 = float(close.rolling(200).mean().iloc[-1]) if len(close) >= 200 else None

        # Trend / signal
        trend = "uptrend" if last > first else "downtrend"
        ma_signal = None
        if ma_50 and ma_200:
            ma_signal = "bullish (golden cross)" if ma_50 > ma_200 else "bearish (death cross)"

        # Risk classification
        if volatility_annual < 15:
            risk = "low"
        elif volatility_annual < 30:
            risk = "moderate"
        else:
            risk = "high"

        # Sharpe ratio (rf=0)
        sharpe = float(returns.mean() / returns.std() * np.sqrt(252)) if returns.std() else None

        insights = [
            f"{symbol.upper()} returned {total_return_pct:.2f}% over the period ({trend}).",
            f"Annualized volatility is {volatility_annual:.2f}% — {risk} risk.",
            f"Maximum drawdown observed: {max_dd:.2f}%.",
        ]
        if ma_signal:
            insights.append(f"MA50 vs MA200 signal: {ma_signal}.")
        if sharpe is not None:
            insights.append(f"Sharpe ratio (rf=0): {sharpe:.2f}.")

        recommendation = "HOLD"
        if total_return_pct > 10 and (ma_signal or "").startswith("bullish") and risk != "high":
            recommendation = "BUY"
        elif total_return_pct < -10 or (ma_signal or "").startswith("bearish"):
            recommendation = "SELL"

        payload = {
            "symbol": symbol.upper(),
            "period": {"start": start, "end": end, "days": days, "observations": int(len(close))},
            "price": {"start": round(first, 4), "end": round(last, 4),
                      "high": round(float(close.max()), 4), "low": round(float(close.min()), 4),
                      "mean": round(float(close.mean()), 4)},
            "performance": {
                "total_return_pct": round(total_return_pct, 4),
                "annualized_return_pct": round(annualized_return, 4),
                "max_drawdown_pct": round(max_dd, 4),
            },
            "risk": {
                "daily_volatility_pct": round(volatility_daily, 4),
                "annual_volatility_pct": round(volatility_annual, 4),
                "sharpe_ratio": round(sharpe, 4) if sharpe is not None else None,
                "classification": risk,
            },
            "technical": {
                "ma_50": round(ma_50, 4) if ma_50 else None,
                "ma_200": round(ma_200, 4) if ma_200 else None,
                "trend": trend,
                "ma_signal": ma_signal,
            },
            "insights": insights,
            "recommendation": recommendation,
        }
        return _ok(payload)
    except ValueError as e:
        return _err(str(e), 400)
    except Exception as e:
        return _err(f"Failed to analyze: {e}", 500)


# ---------------------------------------------------------------------------
# Root / health
# ---------------------------------------------------------------------------
@app.route("/", methods=["GET"])
def index():
    return _ok({
        "service": "Yahoo Finance Flask API",
        "endpoints": {
            "GET  /api/company/<symbol>": "Company information",
            "GET  /api/stock/<symbol>": "Real-time stock data",
            "POST /api/historical": "Historical OHLCV data (JSON body)",
            "POST /api/analyze": "Analytical insights (JSON body)",
        },
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
