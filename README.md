<div align="center">

# 📈 Yahoo Finance Flask API

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.x-black?logo=flask)](https://flask.palletsprojects.com)
[![yfinance](https://img.shields.io/badge/yfinance-0.2.x-orange)](https://github.com/ranaroussi/yfinance)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> REST API that wraps Yahoo Finance data — real-time prices, historical OHLCV, and analytical insights with BUY/HOLD/SELL signals.

**🎓 Part of the [Analytics Vidhya GenAI Pinnacle Plus Program](https://www.analyticsvidhya.com/)**

</div>

---

## 📋 Overview

A production-ready Flask REST API over `yfinance` with 4 endpoints covering company intelligence, live stock data, historical records, and a full analytical engine computing returns, volatility, Sharpe ratio, and MA crossover signals.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Flask 3.x |
| Data Source | yfinance (Yahoo Finance) |
| Data Processing | pandas, numpy |
| Language | Python 3.11 |

---

## 📁 Project Structure

```
1st/
├── app.py            ← Main Flask application (276 lines)
├── test_api.py       ← API test suite
├── requirements.txt
└── README.md
```

---

## 🚀 Setup & Run

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac
pip install -r requirements.txt
python app.py
```

Server starts at `http://localhost:5000`

---

## 🔌 API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| `GET` | `/api/company/<symbol>` | Company name, sector, officers |
| `GET` | `/api/stock/<symbol>` | Live price, change %, volume, market cap |
| `POST` | `/api/historical` | OHLCV records for date range |
| `POST` | `/api/analyze` | Full analytics: returns, volatility, Sharpe, MA signals |

### Quick Test

```bash
# Real-time stock
curl http://localhost:5000/api/stock/AAPL

# Analytical insights
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"symbol":"AAPL","start_date":"2023-01-01","end_date":"2024-12-31"}'
```

---

## 📊 Analytics Engine (POST /api/analyze)

| Metric | Description |
|--------|-------------|
| Total return % | Overall price appreciation in period |
| Annualized return % | CAGR over the period |
| Max drawdown % | Worst peak-to-trough decline |
| Daily / Annual volatility | Std dev of returns |
| Sharpe ratio | Risk-adjusted return (rf = 0) |
| MA50 / MA200 | Moving averages + golden/death cross detection |
| Recommendation | BUY / HOLD / SELL |

---

## 📤 Response Format

```json
{ "status": "success", "data": { ... } }
{ "status": "error",   "message": "..." }
```

---

## 💡 Key Learnings

- Building REST APIs with Flask route decorators and JSON responses
- Fetching and parsing financial data with `yfinance`
- Computing financial metrics: Sharpe ratio, max drawdown, CAGR
- Moving average crossover (golden cross / death cross) signals
- Proper error handling and NaN sanitization for JSON output

---

## 🎓 Program Context

This project is **Assignment 1** of the **Analytics Vidhya GenAI Pinnacle Plus Program** — a structured learning path covering GenAI, ML, DL, NLP, RAG, and AI Agents.

---

## 📄 License

MIT © 2026 [sujitchan431](https://github.com/sujitchan431)
