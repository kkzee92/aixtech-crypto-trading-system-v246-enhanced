# aixtech-crypto-trading-system-v246-enhanced

**v246 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment (including StochRSI, Supertrend proxy, VWAP, MACD histogram proxy, Bollinger Band deviation), advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns from zeekiankok92.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v246

- **Multi-factor strategies**: Combines trend (multi-horizon EMA + Supertrend proxy), momentum (RSI + StochRSI + MACD histogram proxy), volatility (ATR + Bollinger Band width/deviation), volume confirmation (OBV-style + VWAP deviation), and improved regime detection.
- **Adaptive confluence scoring**: Dynamic confidence and size hints based on number of confirming indicators, market regime, volatility, and anomaly score.
- **Advanced anomaly detection**: Flags unusual volume, price gaps, funding extremes, order-flow deviations, indicator divergences, or BB extremes before signal generation.
- **Strengthened zero-trust architecture**: Agents receive only redacted snapshots; no raw keys; deterministic risk gates; immutable audit logs with correlation IDs and HMAC chaining; multi-layer kill switches; agent isolation patterns inspired by AI harness demos.
- **Asset-class specialization**: Distinct logic and risk parameters for BTC (lower risk, wider ATR stops, multi-horizon focus), ETH (funding + relative strength), Alts (relative strength + liquidity), DeFi (higher controls + on-chain proxies).
- **Builds on**: v245, secure-crypto-trading-system-v2, prior aixtech series, and patterns from https://github.com/zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter)
        ↓
Multi-Agent Analysis Layer (specialists — redacted context only)
        ↓
Multi-Factor Strategy Modules (per asset class + refined indicators)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly + volatility + confluence)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced v246)

| Asset Class          | Primary Style                          | Key Indicators                              | Risk Profile |
|----------------------|----------------------------------------|---------------------------------------------|--------------|
| BTC                  | Multi-horizon trend + regime filter    | EMA 20/50/200, StochRSI, MACD proxy, ATR, VWAP, BB | Lower        |
| ETH                  | Trend + funding rate + relative strength| EMA, RSI/StochRSI, MACD, Funding, ETH/BTC   | Medium       |
| Major Alts           | Momentum + relative strength ranking   | RSI, Volume, Correlation to BTC, ATR, BB   | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| ATR, Volume surge, Spread check, Supertrend| Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding                   | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy, Volume, Regime, Supertrend, BB  | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning
- [ ] Agent isolation and redacted context only (AI harness patterns)

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).
