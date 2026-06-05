# Yahoo Finance Flask API

Four Flask endpoints over Yahoo Finance via `yfinance`.

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python app.py
```

Server runs at `http://localhost:5000`.

## Endpoints

### 1. Company Information — `GET /api/company/<symbol>`

Returns full company name, business summary, industry, sector, officers.

```bash
curl http://localhost:5000/api/company/AAPL
```

### 2. Stock Market Data — `GET /api/stock/<symbol>`

Returns market state, current price, change, percent change, volume, market cap.

```bash
curl http://localhost:5000/api/stock/AAPL
```

### 3. Historical Market Data — `POST /api/historical`

JSON body. Returns OHLCV records in date range.

```bash
curl -X POST http://localhost:5000/api/historical \
  -H "Content-Type: application/json" \
  -d "{\"symbol\":\"AAPL\",\"start_date\":\"2024-01-01\",\"end_date\":\"2024-06-30\",\"interval\":\"1d\"}"
```

Fields:
- `symbol` (required)
- `start_date` (required, `YYYY-MM-DD`)
- `end_date` (required, `YYYY-MM-DD`)
- `interval` (optional, default `1d`. Options: `1d`, `1wk`, `1mo`, `1h`, etc.)

### 4. Analytical Insights — `POST /api/analyze`

JSON body. Returns performance, risk, technical signals, and recommendation.

```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d "{\"symbol\":\"AAPL\",\"start_date\":\"2023-01-01\",\"end_date\":\"2024-12-31\"}"
```

Metrics returned:
- Total return, annualized return, max drawdown
- Daily/annual volatility, Sharpe ratio, risk classification
- MA50, MA200, trend, golden/death cross signal
- Plain-English insights and BUY/HOLD/SELL recommendation

## Response Format

```json
{ "status": "success", "data": { ... } }
{ "status": "error",   "message": "..." }
```
