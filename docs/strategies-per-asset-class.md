# Trading Strategies by Asset Class (v246 Enhanced)

Strategies are modular, consume a normalized market snapshot (including multi-horizon indicators, StochRSI, Supertrend proxy, VWAP, MACD histogram proxy, Bollinger Band deviation, and anomaly flags), and emit structured signals. They are designed for independent backtesting and portfolio-level composition under strict risk controls.

All strategies incorporate:
- Multi-horizon trend alignment (EMA + Supertrend proxy)
- Momentum confirmation (RSI + StochRSI + MACD proxy)
- Volatility-aware sizing (ATR + BB width)
- Volume / liquidity / VWAP filters
- Improved regime detection (trending vs ranging)
- Anomaly pre-filter and confluence scoring

## Bitcoin (BTC)

- **Primary**: Multi-horizon trend-following (EMA 20/50/200 + Supertrend alignment) with regime filter and confluence scoring.
- **Secondary**: Mean-reversion in ranging regimes around VWAP or BB when StochRSI/MACD extreme.
- **Filters**: Funding extremes, open interest spikes, realized volatility (ATR), volume confirmation, VWAP/BB deviation.
- **Risk**: Conservative size hints; wider stops relative to ATR. Lower overall heat.

## Ethereum (ETH)

- Similar multi-horizon trend framework with added:
  - Perpetual funding rate awareness
  - ETH/BTC relative strength
  - Optional on-chain proxies (active addresses, gas trends)
  - MACD histogram for momentum confirmation
- Slightly tighter parameters than BTC due to higher beta.

## Major Altcoins (Top ~20 excluding BTC/ETH)

- Relative strength / momentum ranking within basket.
- Breakout on volume confirmation + multi-horizon + StochRSI/MACD alignment + BB expansion.
- Correlation filters vs BTC to reduce pure beta.
- Dynamic sizing based on liquidity and ATR.

## Mid- and Small-Cap Altcoins

- High-volatility breakout or mean-reversion with strict liquidity filters (min 24h volume, bid-ask spread).
- Smaller size hints and tighter daily loss limits.
- Avoid low-liquidity periods; Supertrend + BB for confirmation.

## Stablecoins

- Peg deviation monitoring and cross-venue arbitrage detection.
- Funding / yield opportunity informational signals.
- Minimal risk allocation; used for capital efficiency.

## DeFi Tokens

- Technical multi-factor signals combined with on-chain / narrative proxies (TVL changes, governance, security events).
- Higher risk parameters; stronger drawdown controls.
- Explicit handling of smart-contract risk in rationale.
- BB and Supertrend for volatility regime awareness.

## Portfolio-Level Rules (Applied After Individual Strategies)

- Maximum concurrent positions
- Maximum exposure per asset class
- Correlation-aware concentration limits
- Global daily / weekly drawdown kill switches
- Volatility targeting
- Anomaly score veto (if anomaly exceeds threshold, hold or flatten)
- Confluence score minimums for size scaling

Every strategy signal must pass the deterministic risk gate before any paper order is considered.
