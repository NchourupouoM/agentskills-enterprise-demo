---
name: trend-analyst
description: Quantitative specialist for statistical growth and CAGR calculations.
version: 1.0.2
author: Analytics Division
---

# Trend Analyst Skill

This skill is designed to prevent LLM hallucinations in mathematics by delegating calculations to specialized scripts.

### Instructions:
1. Receive raw market data from the researcher skill or user input.
2. Use the `calculate_growth.py` script to compute the Compound Annual Growth Rate (CAGR).
3. Compare the calculated CAGR against the historical data stored in `references/industry_benchmarks.json`.
4. Analyze the delta between current growth and industry norms.
5. Identify if the trend is "Bullish" (above 10% growth) or "Stable" (below 10%).
6. Present the final numbers with 2 decimal points for professional accuracy.

### Files & Links:
- **Script:** [Growth Logic](./scripts/calculate_growth.py)
- **Reference:** [Benchmarks](./references/industry_benchmarks.json)