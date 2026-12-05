# Finance and markets

Market data, filings, crypto, alternative data, plus tools, models and agent recipes for quant work.

**Reading a line:** `licence` is the source's own licence or terms (read them before reuse) · 🟢 no key needed · 🟡 no key for part of the access · 🔑 free key or sign-up. Every entry links to the provider; [Signal Lab](https://signal-lab.qdt.ai) holds the fine print, the daily check result and the measured score.

[← Back to the README](../README.md)

## Data sources

### Academic Data

- [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) - US and international factor returns (Fama/French 3- and 5-factor, momentum, short- and long-term reversal) and research portfolios sorted on size, value, profitability… `custom terms` · 🟢 no key

### Alternative Data

- [Kaggle Datasets](https://www.kaggle.com/datasets) - Community-uploaded datasets in many formats (CSV, JSON, SQLite, BigQuery and more). What's covered, how far back and how often it's updated depend on each dataset; some… `provider terms` · 🔑 free key
- [Nasdaq Data Link](https://data.nasdaq.com) - Curated catalog of financial, economic and alternative data products from 21 listed publishers, 14 of them Nasdaq-branded (others include Quandl, Sharadar, CB Insights… `provider terms` · 🔑 free key · freemium
- [Wikimedia Pageviews](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/) - Page views for Wikimedia projects (Wikipedia has over 300 language editions, plus Wiktionary, Commons and others). Per-article views: daily or monthly only, from Jul 1… `CC0-1.0` · 🟢 no key

### Crypto

- [Binance API](https://www.binance.com/en/binance-api) - Spot market: 1,300+ trading pairs (1,372 with status TRADING in exchangeInfo, Nov 4, 2026); real-time and historical prices, order books, trades and klines via REST and… `provider terms` · 🟢 no key
- [Blockchain.com Charts and Stats API: Bitcoin network and market time series](https://www.blockchain.com/explorer/api/charts_api) - Bitcoin: /charts/{chart-name}?timespan=...&format=json for charts such as hash-rate, difficulty, transactions-per-second, mempool-size, transaction-fees-usd… `provider terms` · 🟢 no key
- [Blockchair API: blocks, transactions, addresses and stats across 19 blockchains](https://blockchair.com/api) - 19 blockchains (17 mainnets and 2 testnets) in 9 groups, including Bitcoin-like chains (Bitcoin, Bitcoin Cash, Litecoin, Bitcoin SV, Dogecoin, Dash, Groestlcoin, Zcash… `provider terms` · 🟡 no key for part · freemium
- [Blockstream Esplora API (blockstream.info): Bitcoin and Liquid blocks, transactions, mempool and fee estimates](https://github.com/Blockstream/esplora/blob/master/API.md) - Bitcoin mainnet and testnet and the Liquid sidechain: /blocks/tip/height and block, transaction and address endpoints, /mempool (count, vsize, total fees and fee… `custom terms` · 🟢 no key · freemium
- [Coin Metrics Community API: free on-chain and market metrics for crypto assets](https://docs.coinmetrics.io/api/v4/) - Daily asset metrics for Bitcoin, Ethereum and other assets (for example PriceUSD and AdrActCnt, the count of active addresses), from the community subset of Coin… `CC-BY-NC-4.0` · 🟢 no key · freemium
- [Coinbase Exchange market data API: public order books, trades, candles and tickers](https://docs.cdp.coinbase.com/exchange/introduction/welcome) - All Coinbase Exchange products (spot crypto pairs against USD, USDC, EUR, GBP and others): /products, /products/{id}/book (levels 1 to 3), /trades, /candles (OHLCV at… `provider terms` · 🟢 no key
- [CoinGecko](https://www.coingecko.com) - 50M+ tokens across 360+ networks and 2,000+ exchanges (CEX and DEX); prices, market cap, volume, OHLCV, exchange, derivatives and onchain DEX data. `provider terms` · 🔑 free key · freemium
- [CoinMarketCap](https://coinmarketcap.com) - 50M+ tokens and 941+ exchanges tracked; prices, volume, market cap, rankings, exchange, global-metrics and DEX/on-chain data. `provider terms` · 🔑 free key · freemium
- [CoinPaprika API: crypto prices, market caps, volumes and exchanges](https://docs.coinpaprika.com/) - Tickers (price, market cap, volume and changes) for coins, coin metadata, exchanges and markets, historical daily prices (1 year on the free plan; 5 years or full… `provider terms` · 🟢 no key · freemium
- [DefiLlama API: DeFi value locked, stablecoins, yields, DEX volumes and token prices](https://defillama.com/docs/api) - TVL history for DeFi protocols and chains (api.llama.fi), stablecoin circulating supply by asset and chain (stablecoins.llama.fi), yield pools (yields.llama.fi) and… `provider terms` · 🟢 no key · freemium
- [Etherscan API V2: Ethereum accounts, transactions, tokens, contracts and gas](https://docs.etherscan.io/) - Ethereum mainnet and other EVM chains through API V2 (chainid parameter; the free tier covers selected chains only): account balances and transaction lists, ERC-20… `provider terms` · 🔑 free key · freemium
- [Kraken Spot public market data API: tickers, OHLC, order books and trades](https://docs.kraken.com/api/) - Kraken Spot pairs against USD, EUR, GBP, CAD, JPY and other currencies: /0/public/Ticker, /OHLC (up to the most recent 720 completed candles of an interval, plus the… `custom terms` · 🟢 no key
- [mempool.space API: Bitcoin fees, mempool, blocks and mining](https://mempool.space/docs/api) - Bitcoin mainnet (plus testnet and signet): /api/v1/fees/recommended (fastest, half-hour, hour, economy and minimum fee in sat/vB), mempool size and fee histogram, blocks… `custom terms` · 🟢 no key

### Financial

- [Québec non-financial cooperatives: administrative data (Ministère de l'Économie, de l'Innovation et de l'Énergie)](https://www.donneesquebec.ca/recherche/dataset/donnees-administratives-des-cooperatives-non-financieres) - Administrative records for active non-financial cooperatives in Québec: legal name, Québec enterprise number (NEQ), date of incorporation, cooperative category, sector… `CC-BY-4.0` · 🟢 no key
- [South Australian compulsory third party (CTP) insurance scheme data (CTP Regulator)](https://data.sa.gov.au/data/dataset/scheme-data-dashboard) - Data behind the South Australian CTP Regulator's scheme dashboard: claims reported and lodged by accident year, injury severity and body region, claimant role, age and… `CC-BY-4.0` · 🟢 no key
- [US Federal Reserve Board H.10 release notices feed (RSS)](https://www.federalreserve.gov/releases/h10/) - The Federal Reserve Board's RSS feed of notices for the H.10 release of daily rates for major currencies against the US dollar: data availability, corrections to… `custom terms` · 🟢 no key
- [US Federal Reserve Board H.15 release notices feed (RSS)](https://www.federalreserve.gov/releases/h15/) - The Federal Reserve Board's RSS feed of notices for the H.15 selected interest rates release (federal funds, Treasury, commercial paper and other rates): data… `custom terms` · 🟢 no key

### Fundamentals

- [Financial Modeling Prep](https://site.financialmodelingprep.com) - Paid plans: US stocks (Starter), plus UK and Canada (Premium), global (Ultimate); also forex, crypto, financial statements, analyst estimates and economic data. `provider terms` · 🔑 free key · freemium
- [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) - Submissions API: filing history for every EDGAR filer, with metadata such as names, tickers and exchanges. `custom terms` · 🟢 no key
- [SimFin](https://www.simfin.com) - About 5,000 companies, mostly US (the pricing page lists '5,000 US Stocks'); financial statements, 7,000+ financial metrics and daily share prices. `provider terms` · 🔑 free key · freemium

### Market Data

- [Alpaca Market Data API](https://alpaca.markets/data) - US stocks and ETFs (IEX real-time on free; all US exchanges on paid), crypto, options (indicative feed on free); historical data since 2016 with bars, snapshots, and… `provider terms` · 🔑 free key · freemium
- [Alpha Vantage](https://www.alphavantage.co) - Global equities (daily, weekly and monthly series; weekly and monthly cover 25+ years), ETFs, mutual funds, indices, forex, crypto, commodities, fundamentals, economic… `provider terms` · 🔑 free key · freemium
- [Banco Central do Brasil PTAX Exchange Rates (Olinda OData API)](https://dadosabertos.bcb.gov.br/dataset/dolar-americano-usd-todos-os-boletins-diarios) - Daily dollar rates. `custom terms` · 🟢 no key
- [CFTC Commitments of Traders (COT)](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm) - U.S. CFTC-regulated futures and options-on-futures markets: agriculture, energy (petroleum, natural gas, electricity), metals, emissions, currencies, U.S. Treasury and… `custom terms` · 🟢 no key
- [Croatian National Bank (HNB) Exchange Rate API](https://api.hnb.hr/) - HNB's client exchange rate list. `custom terms` · 🟢 no key
- [Deutsche Börse MiFID II delayed data (Xetra, Börse Frankfurt, Eurex)](https://mds.deutsche-boerse.com/mds-en/real-time-data/Delayed-data) - Pre- and post-trade minute files (gzipped newline-delimited JSON, UTC) for Xetra (for example DETR-pretrade / DETR-posttrade), Börse Frankfurt, Börse Frankfurt… `custom terms` · 🟢 no key
- [EODHD (EOD Historical Data)](https://eodhd.com) - 60+ exchanges and 150,000+ tickers worldwide (stocks, ETFs, funds, indices, forex, crypto, bonds); 30+ years of end-of-day history, fundamentals from 1985 for major US… `provider terms` · 🔑 free key · freemium
- [Euronext MiFID II delayed trades files](https://marketdata.euronext.com/data-reporting-service/trades-file) - Delayed post-trade files (zipped CSV, UTC timestamps) for Euronext Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris. `custom terms` · 🟢 no key
- [ExchangeRate-API Open Access endpoint](https://www.exchangerate-api.com/docs/free) - Latest exchange rates from a chosen base currency, JSON, refreshed once a day. `custom terms` · 🟢 no key · freemium
- [Finnhub](https://finnhub.io) - US and international stocks, forex (10+ brokers) and crypto (15+ exchanges); financial statements (30+ years), estimates, earnings, news, ETFs, indices, mutual funds… `provider terms` · 🔑 free key · freemium
- [Frankfurter](https://frankfurter.dev) - Daily FX rates blended across 108 central banks and official sources (103 daily, plus three monthly, one weekly and one quarterly source that stay out of the blend), or… `custom terms` · 🟢 no key
- [IEX Exchange HIST](https://iextrading.com/trading/market-data/) - Daily pcap files (gzip) of the equities feeds IEX Exchange disseminates, available T+1: TOPS (top-of-book quotes and last sale) from Dec 12, 2016, and DEEP… `custom terms` · 🟢 no key
- [J-Quants API](https://jpx-jquants.com/en) - Stocks listed on the Tokyo Stock Exchange only; Free plan: 2 years of daily history ending 12 weeks ago, Listed Issue Master, daily prices (OHLC), valuation indicators… `provider terms` · 🔑 free key · freemium
- [JPX List of TSE-listed Issues](https://www.jpx.co.jp/english/markets/statistics-equities/misc/01.html) - All TSE-listed issues as of the previous month-end (4,444 rows effective Oct 31, 2026): Prime, Standard and Growth domestic stocks, foreign stocks, ETFs/ETNs, REITs and… `custom terms` · 🟢 no key
- [LSEG Delayed Market Data (London Stock Exchange, Turquoise, TRADEcho)](https://dmd.lseg.com/) - Pre- and post-trade files for London Stock Exchange (MIC XLON), Turquoise (TGHL) and Turquoise Europe (TGHE); post-trade only for TRADEcho UK (ECHO) and TRADEcho EU… `custom terms` · 🟢 no key
- [Massive (formerly Polygon.io)](https://massive.com) - US stocks (all US exchanges, dark pools and OTC; data since 2003), options (since 2014), indices (S&P, Dow Jones, FTSE and more; since 2023), forex and crypto pairs… `provider terms` · 🔑 free key · freemium
- [NYSE Group consolidated short interest](https://ftp.nyse.com/NYSEGroupConsolidatedShortInterest/) - Exchange-level totals only, not per-security short interest: the Oct 26, 2026 file had four rows (NYSE, NYSE American, NYSE Arca, NYSE Group) for the Oct 15, 2026… `provider terms` · 🟢 no key
- [NYSE Group daily short sale volume files](https://ftp.nyse.com/ShortData/) - Per-exchange daily files under ShortData/&lt;exchange&gt;shvol/, with year folders (NYSEshvol from 2009) and a current/ folder of recent days (NYSEshvol20261102 to 20261104 on… `provider terms` · 🟢 no key
- [NYSE Group daily symbol mapping files](https://ftp.nyse.com/NYSESymbolMapping/) - Current trading day only in each folder (NYSESymbolMapping held NYSESymbolMapping_20261105.txt/.xml on Nov 5, 2026, about 13,300 rows); no history archive was seen in… `provider terms` · 🟢 no key
- [NYSE Group LULD circuit breaker files](https://ftp.nyse.com/NYSEGroupLULDCircuitBreakers/) - Month folders by year from January 2015 to 2026 plus a current/ folder of recent days (files for Nov 2 to Nov 4, 2026 on Nov 5, 2026). The Nov 4, 2026 file had six… `provider terms` · 🟢 no key
- [NYSE Group SSR circuit breaker files](https://ftp.nyse.com/NYSEGroupSSRCircuitBreakers/) - Year folders from 2015 to 2026 plus a current/ folder of recent days (files for Nov 2 to Nov 4, 2026 on Nov 5, 2026). The Nov 4, 2026 file listed 182 triggers. `provider terms` · 🟢 no key
- [NYSE index options settlement price files](https://ftp.nyse.com/IndexOptions_SettlementPx/) - Daily files from May 11, 2026 (2026/05 folder) to Nov 5, 2026 (checked Nov 5, 2026); five index rows per file. `provider terms` · 🟢 no key
- [NYSE MEF Public listing events JSON](https://ftp.nyse.com/MEF_Public/mef_public.json) - One current snapshot, not a history: the file held 14 events on Nov 5, 2026 (7 new-listing, 4 new-listed-bond, 1 suspend, 1 stock-split, 1 reverse-stock-split), with no… `provider terms` · 🟢 no key
- [Tiingo](https://www.tiingo.com) - 80,000+ tickers: US equities, ETFs, mutual funds and Chinese A-shares (NYSE, NASDAQ, NYSE Arca, NYSE American, Cboe, IEX, OTC, Shanghai, Shenzhen); end-of-day history… `provider terms` · 🔑 free key · freemium
- [Twelve Data](https://twelvedata.com) - Markets by plan: 85 (Ultra), 76 (Pro), 27 (Grow), 3 (free Basic). The free Basic plan card lists real-time US equities and ETFs, real-time forex and real-time crypto… `provider terms` · 🔑 free key · freemium
- [Yahoo Finance](https://finance.yahoo.com) - Quotes, charts and historical data for stocks and indices on many US and international exchanges, plus US futures (CME, CBOT, NYMEX, COMEX, ICE), currency rates and… `provider terms` · 🟢 no key · unofficial

## Tools, models and agent recipes

### Agent Framework

- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) - Tool: agent framework, autonomous. `custom terms` · 🟢 no key · open source
- [Coinbase for Agents](https://docs.cdp.coinbase.com/coinbase-for-agents/overview) - Tool: agent framework, crypto, blockchain. `MIT` · 🔑 free sign-up · open source
- [CrewAI](https://crewai.com) - Tool: agent framework, multi agent. `MIT` · 🟢 no key · open source
- [LangChain](https://www.langchain.com) - Tool: agent framework, llm. `MIT` · 🟢 no key · open source

### Automation

- [Crypto Price Alert Bot]() - Starter Kit. `licence unclear` · 🟢 no key

### Backtesting

- [Backtrader](https://www.backtrader.com) - Tool: backtesting, trading. `GPL-3.0-or-later` · 🟢 no key · open source
- [QuantConnect](https://www.quantconnect.com) - Tool: backtesting, algorithmic trading, cloud. `provider terms` · 🔑 free sign-up · freemium
- [vectorbt](https://github.com/polakowo/vectorbt) - Tool: backtesting, vectorized. `custom terms` · 🟢 no key
- [Zipline Reloaded](https://github.com/stefan-jansen/zipline-reloaded) - Tool: backtesting, trading. `Apache-2.0` · 🟢 no key · open source

### Data

- [Financial News Aggregator]() - Starter Kit. `licence unclear` · 🟢 no key

### Data Pipeline

- [Apache Airflow](https://airflow.apache.org) - Tool: data pipeline, orchestration. `Apache-2.0` · 🟢 no key · open source
- [CCXT](https://github.com/ccxt/ccxt) - Tool: crypto, trading, data pipeline. `MIT` · 🟢 no key · open source
- [DVC](https://dvc.org) - Tool: data pipeline, version control. `Apache-2.0` · 🟢 no key · open source
- [NumPy](https://numpy.org) - Tool: data pipeline, numerical. `BSD-3-Clause` · 🟢 no key · open source
- [OpenBB](https://github.com/openbq-org/OpenBB) - Tool: data pipeline, terminal, market data. `Apache-2.0` · 🟢 no key · open source
- [Pandas](https://pandas.pydata.org) - Tool: data pipeline, analysis. `BSD-3-Clause` · 🟢 no key · open source
- [Prefect](https://www.prefect.io) - Tool: data pipeline, orchestration. `Apache-2.0` · 🟢 no key · open source

### Deep Learning

- [PyTorch](https://pytorch.org) - Tool: deep learning, neural networks. `BSD-3-Clause` · 🟢 no key · open source
- [TensorFlow](https://www.tensorflow.org) - Tool: deep learning, neural networks. `Apache-2.0` · 🟢 no key · open source

### Derivatives

- [Deep Hedging: Hedging Derivatives with Reinforcement Learning](https://arxiv.org/abs/1802.03042) - Model: derivatives, reinforcement learning. `custom terms` · 🟢 no key

### Factor Investing

- [Empirical Asset Pricing via Machine Learning](https://doi.org/10.1093/rfs/hhaa009) - Model: factor research, machine learning. `custom terms` · 🟢 no key

### Financial Analysis

- [Earnings Summary Agent]() - Recipe. `licence unclear` · 🟢 no key

### Forecasting

- [Chronos / Chronos-2 (Amazon Science)](https://arxiv.org/abs/2403.07815) - Model: forecasting, foundation models. `custom terms` · 🟢 no key
- [Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting](https://arxiv.org/abs/2012.07436) - Model: forecasting, transformers. `custom terms` · 🟢 no key
- [N-BEATS: Neural Basis Expansion Analysis for Time Series](https://arxiv.org/abs/1905.10437) - Model: forecasting, deep learning. `custom terms` · 🟢 no key
- [Prophet](https://github.com/meta/prophet) - Tool: forecasting, time series. `MIT` · 🟢 no key · open source
- [StatsForecast](https://github.com/Nixtla/statsforecast) - Tool: forecasting, time series. `Apache-2.0` · 🟢 no key · open source
- [Temporal Fusion Transformer for Interpretable Multi-horizon Forecasting](https://arxiv.org/abs/1912.09363) - Model: forecasting, deep learning, attention. `custom terms` · 🟢 no key
- [TimesFM: A Decoder-Only Foundation Model for Time-Series Forecasting](https://arxiv.org/abs/2310.10688) - Model: forecasting, foundation models. `custom terms` · 🟢 no key

### MLOps

- [MLflow](https://mlflow.org) - Tool: mlops, experiment tracking. `Apache-2.0` · 🟢 no key · open source

### Machine Learning

- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) - Tool: machine learning, reinforcement learning, trading. `MIT` · 🟢 no key · open source
- [Microsoft Qlib](https://github.com/microsoft/qlib) - Tool: machine learning, quantitative, forecasting. `MIT` · 🟢 no key · open source
- [Scikit-learn](https://scikit-learn.org) - Tool: machine learning, modeling. `BSD-3-Clause` · 🟢 no key · open source
- [XGBoost](https://xgboost.readthedocs.io/en/stable/) - Tool: machine learning, boosting. `Apache-2.0` · 🟢 no key · open source

### Monitoring

- [Form 4 Filings Monitor]() - Recipe. `licence unclear` · 🟢 no key
- [SEC Filing Alert Agent]() - Recipe. `licence unclear` · 🟢 no key

### NLP

- [FinBERT](https://huggingface.co/ProsusAI/finbert) - Tool: nlp, sentiment, financial text. `CC-BY-NC-SA-4.0` · 🟢 no key
- [FinGPT: Open-Source Financial LLMs](https://arxiv.org/abs/2306.06031) - Model: llm, financial text. `custom terms` · 🟢 no key

### Portfolio Management

- [Portfolio Health Check Agent]() - Recipe. `licence unclear` · 🟢 no key
- [Portfolio Rebalancing Tool]() - Starter Kit. `licence unclear` · 🟢 no key

### Quant

- [Signal Backtesting Engine]() - Starter Kit. `licence unclear` · 🟢 no key

### Research

- [Factor Backtest Agent]() - Recipe. `licence unclear` · 🟢 no key

### Risk Management

- [Tail-GAN: Learning to Simulate Tail Risk Scenarios](https://arxiv.org/abs/2203.01664) - Model: simulation, generative models. `custom terms` · 🟢 no key

### Sentiment Analysis

- [News Sentiment Agent]() - Recipe. `licence unclear` · 🟢 no key

### Technical Analysis

- [TA-Lib](https://ta-lib.org) - Tool: technical analysis, indicators. `BSD-2-Clause` · 🟢 no key · open source

### Trading

- [Agentic Trading Guardrails Agent]() - Recipe. `licence unclear` · 🟢 no key
- [Crypto Price Alert Agent]() - Recipe. `licence unclear` · 🟢 no key
- [Option Flow Alert Agent]() - Recipe. `licence unclear` · 🟢 no key

### Visualization

- [Dash](https://dash.plotly.com) - Tool: visualization, dashboards. `MIT` · 🟢 no key · open source
- [Plotly](https://plotly.com) - Tool: visualization, charting. `MIT` · 🟢 no key · open source
- [Real-Time Trading Dashboard]() - Starter Kit. `licence unclear` · 🟢 no key
- [Streamlit](https://streamlit.io) - Tool: visualization, dashboards. `Apache-2.0` · 🟢 no key · open source

---

Generated daily from [`data/catalog.json`](../data/catalog.json) by `scripts/build_lists.py`; do not edit by hand. Listing is not endorsement, and nothing here is financial, investment, legal or tax advice. Each source keeps its own licence and terms. Missing a free source? See [CONTRIBUTING.md](../CONTRIBUTING.md).
