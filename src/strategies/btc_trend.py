"""Enhanced multi-factor BTC trend strategy (v246)."""

from typing import Any, Dict
from .base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Multi-horizon trend + momentum + regime strategy for Bitcoin with refined indicators including MACD proxy and BB."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        ema200 = market_snapshot.get("ema200", close)
        rsi = market_snapshot.get("rsi", 50)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        macd_hist = market_snapshot.get("macd_hist", 0)
        atr = market_snapshot.get("atr", close * 0.02)
        bb_deviation = market_snapshot.get("bb_deviation", 0.0)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)
        vwap = market_snapshot.get("vwap", close)
        supertrend_bullish = market_snapshot.get("supertrend_bullish", False)
        anomaly_score = market_snapshot.get("anomaly_score", 0.0)
        regime = market_snapshot.get("regime", "unknown")

        # Anomaly veto
        if anomaly_score > 0.7:
            return {
                "action": "hold",
                "confidence": 0.92,
                "size_hint": 0.0,
                "rationale": "High anomaly score detected — standing aside",
                "metadata": {"asset_class": "BTC", "style": "multi-factor-v246", "anomaly": True, "confluence_score": 0.0},
            }

        # Multi-horizon trend alignment + Supertrend
        bullish_align = close > ema20 > ema50 > ema200 and supertrend_bullish
        bearish_align = close < ema20 < ema50 < ema200 and not supertrend_bullish

        # Momentum (RSI + StochRSI + MACD) and volume/VWAP/BB confirmation
        momentum_ok = (45 < rsi < 75 and stoch_rsi > 0.35 and macd_hist > 0) if bullish_align else (25 < rsi < 55 and stoch_rsi < 0.65 and macd_hist < 0)
        volume_ok = volume_ratio > 0.85
        vwap_ok = (close > vwap) if bullish_align else (close < vwap)
        bb_ok = (bb_deviation > -0.8) if bullish_align else (bb_deviation < 0.8)  # not extreme opposite

        # Simple confluence score
        confirmations = sum([
            bullish_align or bearish_align,
            momentum_ok,
            volume_ok,
            vwap_ok,
            bb_ok,
            regime == "trending",
        ])
        confluence_score = confirmations / 6.0

        if regime == "trending" and bullish_align and momentum_ok and volume_ok and vwap_ok and confluence_score > 0.65:
            action = "buy"
            confidence = min(0.90, 0.55 + confluence_score * 0.35 + (volume_ratio - 1) * 0.05)
            size_hint = min(0.028, 0.012 + (atr / close) * 0.35 * confluence_score)
            rationale = "Multi-horizon EMA + Supertrend + MACD/StochRSI/RSI momentum + volume/VWAP/BB confirmation in trending regime"
        elif regime == "trending" and bearish_align and momentum_ok and volume_ok and vwap_ok and confluence_score > 0.65:
            action = "sell"
            confidence = min(0.85, 0.50 + confluence_score * 0.3)
            size_hint = min(0.028, 0.012 + (atr / close) * 0.35 * confluence_score)
            rationale = "Multi-horizon EMA + Supertrend + momentum + volume/VWAP/BB confirmation in trending regime"
        else:
            action = "hold"
            confidence = 0.22
            size_hint = 0.0
            rationale = f"No clear multi-factor alignment (regime={regime}, RSI={rsi:.1f}, confluence={confluence_score:.2f})"

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": round(size_hint, 4),
            "rationale": rationale,
            "metadata": {
                "asset_class": "BTC",
                "style": "multi-factor-trend-v246",
                "regime": regime,
                "anomaly_score": anomaly_score,
                "confluence_score": round(confluence_score, 3),
                "indicators": {
                    "ema_align": bullish_align or bearish_align,
                    "supertrend": supertrend_bullish,
                    "rsi": rsi,
                    "stoch_rsi": stoch_rsi,
                    "macd_hist": macd_hist,
                    "volume_ratio": volume_ratio,
                    "vwap_dev": (close - vwap) / close if close else 0,
                    "bb_deviation": bb_deviation,
                },
            },
        }
