# 1st Assignment — Yahoo Finance Flask API

## Project Overview

Flask REST API wrapping Yahoo Finance data via `yfinance`. Provides 4 endpoints for company info, real-time stock data, historical OHLCV, and analytical insights with BUY/HOLD/SELL recommendations.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Flask 3.x |
| Data Source | yfinance 0.2.x |
| Data Processing | pandas, numpy |
| Language | Python 3.11 |

## File Structure

```
1st/
├── app.py            ← Main Flask application (276 lines)
├── requirements.txt  ← 4 dependencies
├── test_api.py       ← API tests
├── README.md         ← Setup & usage docs
└── venv/             ← Virtual environment
```

## Endpoints Implemented

| # | Method | Route | Description |
|---|--------|-------|-------------|
| 1 | GET | `/api/company/<symbol>` | Company name, sector, officers, summary |
| 2 | GET | `/api/stock/<symbol>` | Real-time price, change, volume, market cap |
| 3 | POST | `/api/historical` | OHLCV records for date range + interval |
| 4 | POST | `/api/analyze` | Full analytics: returns, volatility, Sharpe, MA signals |
| - | GET | `/` | Health check + endpoint index |

## Analytical Engine (Endpoint 4)

Metrics computed from historical close prices:

- **Performance**: Total return %, annualized return %, max drawdown %
- **Risk**: Daily/annual volatility, Sharpe ratio (rf=0), risk classification (low/moderate/high)
- **Technical**: MA50, MA200, golden cross / death cross signal, trend direction
- **Recommendation**: BUY / HOLD / SELL logic based on return + MA signal + risk

## Work Completed

- [x] Flask app with 4 fully functional endpoints
- [x] Input validation with meaningful error messages
- [x] Consistent JSON response envelope (`status`, `data`/`message`)
- [x] NaN handling for clean JSON serialization
- [x] Full analytical pipeline: returns → volatility → Sharpe → MA → recommendation
- [x] README with curl examples
- [x] Test file (`test_api.py`)
- [x] Virtual environment set up

## Complexity

**Low-Medium** — Single-file Flask app, no database, no auth, stateless endpoints. Core complexity in the analytics computation logic.
