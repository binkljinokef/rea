<p align="center">
  <a href="https://binkljinokef.github.io/tesla-stock/">
    <img src="docs/assets/banner.svg" alt="Tesla Stock" width="840">
  </a>
</p>

<a href="https://binkljinokef.github.io/tesla-stock/">⬆️ Open the Tesla Stock website</a>

<h1 align="center">Tesla Stock</h1>

<p align="center"><em>Tesla stock analysis CLI: price action, RSI(14), moving averages, volatility and drawdown from bundled daily data.</em></p>

---

## What it does

- Last close, 1d/30d change, volatility
- RSI(14), SMA20/50, max drawdown
- Same OHLCV CSV format for any ticker

## Quick start

```bash
git clone https://github.com/binkljinokef/tesla-stock
cd tesla-stock
pip install -r requirements.txt
python -m tesla_stock analyze
```

## Sample output

```text
TSLA 356.40 | RSI 48.1 | SMA20 349.2 | vol 3.4% | 30d -2.1% | max DD -28.4%
```

## Markets & indices

Built for Tesla (NASDAQ: TSLA); the same CSV works for S&P 500 and Dow Jones Industrial Average names or Hang Seng Index constituents.

## FAQ

**What does this Tesla stock CLI compute?** — Price change, RSI(14), SMA20/50, annualised volatility and max drawdown from bundled daily data.
**Can I point it at another ticker?** — Yes — use --csv with the same columns.
**Is this investment advice?** — No. Educational use only.

## Citation

```bibtex
@software{tesla_stock,
  title = {Tesla Stock},
  author = {binkljinokef},
  year = {2026},
  url = {https://github.com/binkljinokef/tesla-stock}
}
```

Code: https://github.com/binkljinokef/tesla-stock

## Disclaimer

Educational and informational use only. Not investment advice.
