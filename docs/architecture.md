# Architecture Overview (v246)

Modular, educational framework for paper-only automated cryptocurrency trading information systems.

## Layers

1. **Data Ingestion**: Normalized market snapshots with multi-horizon indicators, anomaly scores, regime flags. Supports REST/WS fallbacks and multi-source validation.
2. **Multi-Agent Analysis**: Specialist agents operate on redacted snapshots only (no secrets, limited context). Inspired by AI coding-agent harness patterns.
3. **Strategy Modules**: Per-asset-class multi-factor generators producing structured signals.
4. **Deterministic Risk Gate**: Hard-coded, non-negotiable checks before any paper action.
5. **Paper Execution**: Simulated fills only.
6. **Audit & Monitoring**: Immutable HMAC-chained logs, kill switches, observability.

All components emphasize capital preservation, auditability, and zero-trust principles.
