---
name: market-researcher
description: Expert in deep web exploration and competitive intelligence gathering.
version: 1.0.0
author: Intelligence System Dept.
---

# Market Researcher Skill

This skill enables the agent to perform structured market discovery. It focuses on identifying key players and market volume.

### Instructions:
1. Identify the primary market sector and geographic scope from the user query.
2. Execute the `web_search.py` script to simulate data retrieval from major industrial databases.
3. Cross-reference findings with the list of trusted sources found in `references/trusted_sources.md`.
4. Extract the following data points:
    - Current market size (USD).
    - Top 3 competitors by market share.
    - Most recent technological breakthrough in the sector.
5. If data is missing, prioritize the latest news articles from 2025-2026.

### Files & Links:
- **Script:** [Simulated Search](./scripts/web_search.py)
- **Reference:** [Trusted Sources](./references/trusted_sources.md)