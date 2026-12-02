# Free financial and research data sources: a curated, awesome-style list

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24401248.svg)](https://doi.org/10.5281/zenodo.24401248)
[![GitHub stars](https://img.shields.io/github/stars/quantumdatatechnologies/signal-lab-catalog?style=flat&logo=github)](https://github.com/quantumdatatechnologies/signal-lab-catalog/stargazers)
[![Updated daily](https://github.com/quantumdatatechnologies/signal-lab-catalog/actions/workflows/refresh-data.yml/badge.svg)](https://github.com/quantumdatatechnologies/signal-lab-catalog/actions/workflows/refresh-data.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)

A growing catalog of free data sources, updated daily: market data and FX (Alpha Vantage, Frankfurter, Yahoo Finance), crypto (CoinGecko, Binance), filings and fundamentals (SEC EDGAR, SimFin), central banks and macro (FRED, ECB, BIS, Bank of England, World Bank), plus energy, trade, shipping, weather and research sources. Each line shows the source's **licence** and whether it needs a **sign-up or API key**, so you can tell what is free to use before you build on it.

[Signal Lab](https://signal-lab.qdt.ai) is built for AI agents first and people too. This repository is its open, browsable part: the lists below, a downloadable snapshot (JSON and CSV), the published scoring method and a free [MCP server](docs/connect.md) for assistants such as Claude, Cursor and Gemini CLI.

Every entry records what the source offers, what sign-up it needs, its licence (with the fine print read for you) and the result of a daily, polite reachability check. We only list sources whose terms we have read, and we do not accept sponsored or paid placements.

## Contents

- [Finance and markets](#finance-and-markets)
- [Browse every topic](#browse-every-topic)
- [Use it with an AI assistant](#use-it-with-an-ai-assistant)
- [Download the data](#download-the-data)
- [ML methods library](#ml-methods-library)
- [Methodology](#methodology)
- [Contribute](#contribute)
- [Licence](#licence)
- [How to cite](#how-to-cite)

**Reading a line:** `licence` is the source's own licence or terms · 🟢 no key needed · 🟡 no key for part of the access · 🔑 free key or sign-up. Free tiers, limits and licences belong to the data providers and can change, so check the provider's terms before reuse.

## Finance and markets

{{FINANCE_SECTIONS}}

The full finance list, including every tool and model, is in [lists/finance-and-markets.md](lists/finance-and-markets.md).

## Browse every topic

{{TOPIC_LINKS}}

Looking for something specific? Search the live catalog with the [MCP server](docs/connect.md) or on [signal-lab.qdt.ai](https://signal-lab.qdt.ai).

## Use it with an AI assistant

[![Signal Lab MCP connector](https://glama.ai/mcp/connectors/io.github.QDThead/signal-lab/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.QDThead/signal-lab)

The Signal Lab MCP server is free, read-only and needs no API key or sign-in:

```
https://signal-lab.qdt.ai/api/mcp
```

Claude, Cursor, Gemini CLI, Mistral Le Chat, Perplexity and Microsoft Copilot Studio setup steps are in **[docs/connect.md](docs/connect.md)**. Useful first calls: `list_filters`, `search_catalog`, `get_entry`, `compare_entries`, `export_catalog`, `whats_new`. See also the [examples](examples/).

## Download the data

`data/catalog.json` and `data/catalog.csv` are a snapshot of the catalog, regenerated every day by a GitHub Actions workflow that runs `scripts/refresh.py` against the public MCP server. This README and the files in `lists/` are generated from the same snapshot. Columns include `id`, `name`, `url`, `licence`, `licence_url`, `licence_note`, `auth`, `badge`, `category`, `domain`, `type`, `description`, `free_tier_limits`, `rate_limits`, `docs_url`, `signal_lab_url`, `tasks`, `last_verified` and `attribution`. The `meta` block in the JSON file records the source and generation time.

The same data is available live at [catalog.json](https://signal-lab.qdt.ai/catalog.json) and [catalog.csv](https://signal-lab.qdt.ai/catalog.csv). The live site is the source of truth.

**Licence caveat:** the catalog as a compilation is CC BY 4.0, but every listed source keeps its own licence and terms. Check the `licence` and `licence_note` for each entry and the provider's terms before reuse. See [LICENSE-DATA.md](LICENSE-DATA.md).

The lists on this page leave out crime and policing statistics, race and ethnicity data, and person-level records. The full catalog on the site and in `data/` is not filtered this way, and each entry there carries its own handling notes.

## ML methods library

[`ml-methods/`](ml-methods/) is a small, curated library of machine-learning and statistical methods for finance and research data: what each method is for, when not to use it, a few hand-checked materials, and scores that say whether code or a reviewer set them. See [ml-methods/README.md](ml-methods/README.md).

## Methodology

Entries are checked once a day and given a measured score (v2) built only from measurements and reviewed licence and auth fields. Summary and link: [methodology/README.md](methodology/README.md).

## Contribute

Know a free source we are missing, or see something wrong? Open an issue or email signal-lab@qdt.ai. See [CONTRIBUTING.md](CONTRIBUTING.md). Code fixes are welcome too; the README and `lists/` are generated, so change `scripts/README.template.md` or `scripts/build_lists.py` rather than the output.

If the catalog saves you time, a ⭐ on this repository helps other people find it.

## Licence

Code: [MIT](LICENSE). Data: [CC BY 4.0](LICENSE-DATA.md) with the per-entry caveat above.

Information and education only. Not financial, investment, legal or tax advice. Free tiers, limits and licences belong to the data providers and can change; Signal Lab is not affiliated with or endorsed by any provider. Signal Lab is operated by Quantum Data Technologies Ltd.

## How to cite

Quantum Data Technologies (2026). *Signal Lab: free data sources for AI agents (catalog snapshot)*. Zenodo. https://doi.org/10.5281/zenodo.24401248

This DOI always resolves to the latest version. A `CITATION.cff` file is included for reference managers and GitHub's "Cite this repository" button.
