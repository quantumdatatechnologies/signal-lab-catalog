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

### Prices, FX and crypto

- [AFM (Netherlands) register of significant net short positions in shares (current, CSV export)](https://www.afm.nl/en/sector/registers/meldingenregisters/netto-shortposities-actueel) - The Dutch regulator's register of significant net short positions in shares (holder, issuer, ISIN, net short position %, position date), with a one-click CSV export of… `custom terms` · 🟢 no key
- [Alpaca Market Data API](https://alpaca.markets/data) - US stocks and ETFs (IEX real-time on free; all US exchanges on paid), crypto, options (indicative feed on free); historical data since 2016 with bars, snapshots, and… `provider terms` · 🔑 free key · freemium
- [Alpha Vantage](https://www.alphavantage.co) - Global equities (daily, weekly and monthly series; weekly and monthly cover 25+ years), ETFs, mutual funds, indices, forex, crypto, commodities, fundamentals, economic… `provider terms` · 🔑 free key · freemium
- [ASIC short position reports (daily aggregate short positions per ASX stock, with 12-month history)](https://www.asic.gov.au/regulatory-resources/markets/short-selling/short-position-reports-table/) - ASIC's daily aggregated short positions per ASX-listed stock (reported by short sellers), with a rolling 12-month per-stock history, as CSV files behind the report table… `CC-BY-4.0` · 🟢 no key
- [Banca d'Italia exchange rates REST API (daily rates for ~150 currencies vs euro and US dollar)](https://tassidicambio.bancaditalia.it/terzevalute-wf-ui-web/) - Banca d'Italia's exchange-rate service: daily, monthly and annual rates for about 150 currencies against the euro and the US dollar, with a free REST API (JSON, CSV… `custom terms` · 🟢 no key
- [Banco Central de la República Argentina (BCRA) exchange statistics API (Estadísticas Cambiarias v1.0)](https://www.bcra.gob.ar/apis-banco-central/) - BCRA's free REST API for official exchange quotations: the daily table of currencies against the peso (tipo de pase and tipo de cotización) and per-currency history, in… `custom terms` · 🟢 no key
- [Banco Central do Brasil PTAX Exchange Rates (Olinda OData API)](https://dadosabertos.bcb.gov.br/dataset/dolar-americano-usd-todos-os-boletins-diarios) - Daily dollar rates. `custom terms` · 🟢 no key
- [Banco de Guatemala exchange-rate web service (TipoCambio SOAP)](https://www.banguat.gob.gt/variables/ws/TipoCambio.asmx) - Banguat's public SOAP web service for the quetzal reference exchange rate: today's USD rate, rates for a date range, and other currencies. `custom terms` · 🟢 no key
- [Bank of Albania official "Fixed" exchange rate (daily lek rates, with archive)](https://www.bankofalbania.org/Markets/Official_exchange_rate/) - The Bank of Albania's official "Fixed" lek reference rate against the US dollar, euro, pound and other currencies: a single daily reference set from interbank quotes… `custom terms` · 🟢 no key
- [Bank of Canada commodity price index (BCPI), total and sub-indexes](https://www.bankofcanada.ca/rates/price-indexes/bcpi/) - The Bank of Canada commodity price index, a chain Fisher index of the spot or transaction prices of Canadian commodity exports in US dollars, with energy, metals and… `custom terms` · 🟢 no key
- [Bank of England estimated yield curves (gilt nominal, real and inflation; OIS)](https://www.bankofengland.co.uk/statistics/yield-curves) - The Bank of England's daily estimated UK yield curves: nominal and real gilt curves and implied inflation, plus sterling OIS curves, as spot and forward rates by… `custom terms` · 🟢 no key
- [Binance API](https://www.binance.com/en/binance-api) - Spot market: 1,300+ trading pairs (1,372 with status TRADING in exchangeInfo, Nov 4, 2026); real-time and historical prices, order books, trades and klines via REST and… `provider terms` · 🟢 no key
- [Blockchain.com Charts and Stats API: Bitcoin network and market time series](https://www.blockchain.com/explorer/api/charts_api) - Bitcoin: /charts/{chart-name}?timespan=...&format=json for charts such as hash-rate, difficulty, transactions-per-second, mempool-size, transaction-fees-usd… `provider terms` · 🟢 no key
- [Blockchair API: blocks, transactions, addresses and stats across 19 blockchains](https://blockchair.com/api) - 19 blockchains (17 mainnets and 2 testnets) in 9 groups, including Bitcoin-like chains (Bitcoin, Bitcoin Cash, Litecoin, Bitcoin SV, Dogecoin, Dash, Groestlcoin, Zcash… `provider terms` · 🟡 no key for part · freemium
- [Blockstream Esplora API (blockstream.info): Bitcoin and Liquid blocks, transactions, mempool and fee estimates](https://github.com/Blockstream/esplora/blob/master/API.md) - Bitcoin mainnet and testnet and the Liquid sidechain: /blocks/tip/height and block, transaction and address endpoints, /mempool (count, vsize, total fees and fee… `custom terms` · 🟢 no key · freemium
- [Central Bank of Bosnia and Herzegovina daily exchange rate list](https://www.cbbh.ba/CurrencyExchange/?lang=en) - The CBBH's daily convertible mark (BAM) exchange rate list: buying, middle and selling rates per currency, with a date picker for past lists. `custom terms` · 🟢 no key
- [Central Bank of Uzbekistan official exchange rates (JSON archive)](https://cbu.uz/en/arkhiv-kursov-valyut/json/) - The CBU's official soum exchange rates for all quoted currencies as JSON (current day, or by currency and date in the archive path), with names in Uzbek, Russian and… `custom terms` · 🟢 no key
- [CFTC Commitments of Traders (COT)](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm) - U.S. CFTC-regulated futures and options-on-futures markets: agriculture, energy (petroleum, natural gas, electricity), metals, emissions, currencies, U.S. Treasury and… `custom terms` · 🟢 no key
- [Coin Metrics Community API: free on-chain and market metrics for crypto assets](https://docs.coinmetrics.io/api/v4/) - Daily asset metrics for Bitcoin, Ethereum and other assets (for example PriceUSD and AdrActCnt, the count of active addresses), from the community subset of Coin… `CC-BY-NC-4.0` · 🟢 no key · freemium
- [Coinbase Exchange market data API: public order books, trades, candles and tickers](https://docs.cdp.coinbase.com/exchange/introduction/welcome) - All Coinbase Exchange products (spot crypto pairs against USD, USDC, EUR, GBP and others): /products, /products/{id}/book (levels 1 to 3), /trades, /candles (OHLCV at… `provider terms` · 🟢 no key
- [CoinGecko](https://www.coingecko.com) - 50M+ tokens across 360+ networks and 2,000+ exchanges (CEX and DEX); prices, market cap, volume, OHLCV, exchange, derivatives and onchain DEX data. `provider terms` · 🔑 free key · freemium
- [CoinMarketCap](https://coinmarketcap.com) - 50M+ tokens and 941+ exchanges tracked; prices, volume, market cap, rankings, exchange, global-metrics and DEX/on-chain data. `provider terms` · 🔑 free key · freemium
- [CoinPaprika API: crypto prices, market caps, volumes and exchanges](https://docs.coinpaprika.com/) - Tickers (price, market cap, volume and changes) for coins, coin metadata, exchanges and markets, historical daily prices (1 year on the free plan; 5 years or full… `provider terms` · 🟢 no key · freemium
- [Croatian National Bank (HNB) Exchange Rate API](https://api.hnb.hr/) - HNB's client exchange rate list. `custom terms` · 🟢 no key
- [Danmarks Nationalbank daily exchange rates (XML)](https://www.nationalbanken.dk/en/what-we-do/stable-prices-monetary-policy-and-the-danish-economy/exchange-rates) - Danmarks Nationalbank's daily krone exchange rates (DKK per 100 units) for ~30 currencies as one XML file, matching the rates table on its site. `custom terms` · 🟢 no key
- [DefiLlama API: DeFi value locked, stablecoins, yields, DEX volumes and token prices](https://defillama.com/docs/api) - TVL history for DeFi protocols and chains (api.llama.fi), stablecoin circulating supply by asset and chain (stablecoins.llama.fi), yield pools (yields.llama.fi) and… `provider terms` · 🟢 no key · freemium
- [Deutsche Börse MiFID II delayed data (Xetra, Börse Frankfurt, Eurex)](https://mds.deutsche-boerse.com/mds-en/real-time-data/Delayed-data) - Pre- and post-trade minute files (gzipped newline-delimited JSON, UTC) for Xetra (for example DETR-pretrade / DETR-posttrade), Börse Frankfurt, Börse Frankfurt… `custom terms` · 🟢 no key
- [EBA EU-wide Transparency Exercise (bank-by-bank capital, P&L, credit and sovereign exposures, CSV)](https://www.eba.europa.eu/risk-and-data-analysis/risk-analysis/eu-wide-transparency-exercise) - The EBA's yearly bank-by-bank supervisory data release for about 120 large EU/EEA banks: capital and leverage, RWAs, profit and loss, assets and liabilities… `custom terms` · 🟢 no key
- [ECB Banking Supervision: list of supervised entities (significant and less significant banks, XLSX)](https://www.bankingsupervision.europa.eu/framework/supervised-banks/html/index.en.html) - The ECB's periodically updated list of banks in the euro-area Single Supervisory Mechanism: significant institutions directly supervised by the ECB (group and… `custom terms` · 🟢 no key
- [ECB euro foreign exchange reference rates (daily XML/CSV files)](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) - The ECB's own daily euro reference rates against about 30 currencies, as a web table and as small keyless XML/CSV files (latest day, last 90 days, full history since… `custom terms` · 🟢 no key
- [EIOPA Solvency II risk-free interest rate (RFR) term structures (monthly curves by currency)](https://www.eiopa.europa.eu/tools-and-data/risk-free-interest-rate-term-structures_en) - EIOPA's monthly risk-free interest-rate term structures (EUR and other currencies, with volatility and symmetric adjustments) used for Solvency II technical provisions… `custom terms` · 🟢 no key
- [EODHD (EOD Historical Data)](https://eodhd.com) - 60+ exchanges and 150,000+ tickers worldwide (stocks, ETFs, funds, indices, forex, crypto, bonds); 30+ years of end-of-day history, fundamentals from 1985 for major US… `provider terms` · 🔑 free key · freemium
- [ESMA FIRDS: MiFID II financial instrument reference data (daily full and delta files of EU-traded instruments, with a JSON file-list endpoint)](https://registers.esma.europa.eu/publication/searchRegister?core=esma_registers_firds) - ESMA's Financial Instruments Reference Data System: the EU register of instruments admitted to trading on EU venues (ISIN, CFI, venue, issuer, dates), published as dated… `custom terms` · 🟢 no key
- [ESMA interim MiCA register (crypto-asset service providers, ART/EMT issuers, white papers, non-compliant entities, CSV)](https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/markets-crypto-assets-regulation-mica) - ESMA's interim register under the EU Markets in Crypto-Assets Regulation, as five CSV files republished at regular intervals: authorised crypto-asset service providers… `custom terms` · 🟢 no key
- [Etherscan API V2: Ethereum accounts, transactions, tokens, contracts and gas](https://docs.etherscan.io/) - Ethereum mainnet and other EVM chains through API V2 (chainid parameter; the free tier covers selected chains only): account balances and transaction lists, ERC-20… `provider terms` · 🔑 free key · freemium
- [Euronext MiFID II delayed trades files](https://marketdata.euronext.com/data-reporting-service/trades-file) - Delayed post-trade files (zipped CSV, UTC timestamps) for Euronext Amsterdam, Brussels, Dublin, Lisbon, Milan, Oslo and Paris. `custom terms` · 🟢 no key
- [ExchangeRate-API Open Access endpoint](https://www.exchangerate-api.com/docs/free) - Latest exchange rates from a chosen base currency, JSON, refreshed once a day. `custom terms` · 🟢 no key · freemium
- [fawazahmed0 exchange-api (free daily currency rates JSON on jsDelivr, CC0)](https://github.com/fawazahmed0/exchange-api) - A free, keyless open-source currency API: daily JSON files for 200+ fiscal currencies, cryptocurrencies and metals, any base currency, with dated snapshots, served from… `CC0-1.0` · 🟢 no key
- [Federal Reserve Board nominal Treasury yield curve (Gürkaynak-Sack-Wright, daily since 1961)](https://www.federalreserve.gov/data/nominal-yield-curve.htm) - Federal Reserve staff estimates of the U.S. Treasury nominal yield curve: daily fitted Svensson parameters, zero-coupon yields, par yields and forward rates across… `custom terms` · 🟢 no key
- [Federal Reserve Board TIPS yield curve and inflation compensation (daily)](https://www.federalreserve.gov/data/tips-yield-curve-and-inflation-compensation.htm) - Federal Reserve staff estimates of the real (TIPS) yield curve and the matching inflation compensation (breakeven inflation) by maturity, daily, as a downloadable file. `custom terms` · 🟢 no key
- [Federal Reserve Board: Large Commercial Banks release (quarterly ranking of US banks with $300 million+ assets)](https://www.federalreserve.gov/releases/lbr/) - The Fed's quarterly list of every domestically chartered insured US commercial bank with $300 million or more in consolidated assets: rank, bank and holding-company… `custom terms` · 🟢 no key
- [Finnhub](https://finnhub.io) - US and international stocks, forex (10+ brokers) and crypto (15+ exchanges); financial statements (30+ years), estimates, earnings, news, ETFs, indices, mutual funds… `provider terms` · 🔑 free key · freemium
- [Frankfurter](https://frankfurter.dev) - Daily FX rates blended across 108 central banks and official sources (103 daily, plus three monthly, one weekly and one quarterly source that stay out of the blend), or… `custom terms` · 🟢 no key
- [Gold-API.com free spot price API (gold, silver, platinum, palladium, copper, bitcoin, ethereum)](https://gold-api.com/) - A free JSON price API for spot gold, silver, platinum, palladium, copper, bitcoin and ethereum (per troy ounce for metals): keyless real-time (provider-claimed… `custom terms` · 🟡 no key for part · freemium
- [IEX Exchange HIST](https://iextrading.com/trading/market-data/) - Daily pcap files (gzip) of the equities feeds IEX Exchange disseminates, available T+1: TOPS (top-of-book quotes and last sale) from Dec 12, 2016, and DEEP… `custom terms` · 🟢 no key
- [IMF Exchange Rates (ER) dataset (IMF Data portal and API)](https://data.imf.org/en/datasets/IMF.STA:ER) - The IMF's exchange-rate dataset: national currencies against the US dollar, the SDR and the euro, as period averages and end-of-period rates for most member countries… `custom terms` · 🟢 no key
- [IMF Primary Commodity Prices (PCPS) dataset](https://data.imf.org/en/datasets/IMF.RES:PCPS) - The IMF's primary commodity price system: monthly benchmark prices and price indices for energy, metals, food and agricultural raw materials, on the IMF Data portal with… `custom terms` · 🟢 no key
- [J-Quants API](https://jpx-jquants.com/en) - Stocks listed on the Tokyo Stock Exchange only; Free plan: 2 years of daily history ending 12 weeks ago, Listed Issue Master, daily prices (OHLC), valuation indicators… `provider terms` · 🔑 free key · freemium
- [JPX List of TSE-listed Issues](https://www.jpx.co.jp/english/markets/statistics-equities/misc/01.html) - All TSE-listed issues as of the previous month-end (4,444 rows effective Oct 31, 2026): Prime, Standard and Growth domestic stocks, foreign stocks, ETFs/ETNs, REITs and… `custom terms` · 🟢 no key
- [JPX statistics pages: short selling value, outstanding margin trading, trading by type of investors, derivatives statistics (Tokyo Stock Exchange / Osaka Exchange)](https://www.jpx.co.jp/english/markets/statistics-equities/short-selling/index.html) - JPX's free statistics pages for the Tokyo and Osaka markets: daily short-selling value, outstanding margin trading (daily and weekly), trading by type of investors… `custom terms` · 🟢 no key
- [Korea Financial Services Commission bond price information API (KRX bond market prices, data.go.kr)](https://www.data.go.kr/data/15094784/openapi.do) - The FSC's free OpenAPI (data.go.kr) of daily KRX bond-market prices by market (government, small-lot and general bonds): prices, yields and volumes by issue and date. `custom terms` · 🔑 free key
- [Korea Financial Services Commission index price information API (KOSPI and other KRX indices, data.go.kr)](https://www.data.go.kr/data/15094807/openapi.do) - The FSC's free OpenAPI (data.go.kr) of daily levels for the main KRX stock, bond and derivatives indices (KOSPI, KOSDAQ and others): open, high, low, close and change by… `custom terms` · 🔑 free key
- [Korea Financial Services Commission securities products price API (ETF, ETN, ELW daily prices, data.go.kr)](https://www.data.go.kr/data/15094806/openapi.do) - The FSC's free OpenAPI (data.go.kr) of daily prices for KRX-listed ETFs, ETNs and ELWs: close, change, NAV/IV, volume and value by date. `custom terms` · 🔑 free key
- [Korea Financial Services Commission stock price information API (KRX daily prices, data.go.kr)](https://www.data.go.kr/data/15094808/openapi.do) - The FSC's free OpenAPI (data.go.kr) of daily prices for KRX-listed stocks, beneficiary certificates and subscription warrants: open, high, low, close, volume, value and… `custom terms` · 🔑 free key
- [Kraken Spot public market data API: tickers, OHLC, order books and trades](https://docs.kraken.com/api/) - Kraken Spot pairs against USD, EUR, GBP, CAD, JPY and other currencies: /0/public/Ticker, /OHLC (up to the most recent 720 completed candles of an interval, plus the… `custom terms` · 🟢 no key
- [LSEG Delayed Market Data (London Stock Exchange, Turquoise, TRADEcho)](https://dmd.lseg.com/) - Pre- and post-trade files for London Stock Exchange (MIC XLON), Turquoise (TGHL) and Turquoise Europe (TGHE); post-trade only for TRADEcho UK (ECHO) and TRADEcho EU… `custom terms` · 🟢 no key
- [Massive (formerly Polygon.io)](https://massive.com) - US stocks (all US exchanges, dark pools and OTC; data since 2003), options (since 2014), indices (S&P, Dow Jones, FTSE and more; since 2023), forex and crypto pairs… `provider terms` · 🔑 free key · freemium
- [mempool.space API: Bitcoin fees, mempool, blocks and mining](https://mempool.space/docs/api) - Bitcoin mainnet (plus testnet and signet): /api/v1/fees/recommended (fastest, half-hour, hour, economy and minimum fee in sat/vB), mempool size and fee histogram, blocks… `custom terms` · 🟢 no key
- [Metals.Dev API free plan (spot precious and base metal prices, 100 requests/month)](https://metals.dev/pricing) - Metals.Dev's JSON API for spot gold, silver, platinum, palladium and base metals plus currencies, with 60-second updates, but the free plan is capped at 100 requests a… `custom terms` · 🔑 free key · freemium
- [Nasdaq Trader current trading halts (RSS feed and page: U.S. equity halts, LULD pauses, regulatory halts)](https://www.nasdaqtrader.com/trader.aspx?id=tradehalts) - Nasdaq Trader's list of currently halted U.S. securities (symbol, issue name, market, halt date and time in Eastern Time, reason code) as a web table and an RSS feed… `custom terms` · 🟢 no key
- [Nasdaq Trader Regulation SHO threshold securities list (daily file of stocks with persistent fails-to-deliver)](https://www.nasdaqtrader.com/trader.aspx?id=regshothreshold) - Nasdaq's daily pipe-delimited list of Nasdaq-listed securities on the Regulation SHO threshold list (aggregate fails to deliver of 10,000 shares or more, at least 0.5%… `custom terms` · 🟢 no key
- [Nasdaq Trader symbol directory files (nasdaqlisted.txt, otherlisted.txt)](https://www.nasdaqtrader.com/trader.aspx?id=symboldirdefs) - Nasdaq's daily pipe-delimited reference files of every Nasdaq-listed security (market tier, ETF flag, financial status, round lot) and of NYSE, NYSE American, Cboe and… `custom terms` · 🟢 no key
- [National Bank of Georgia official exchange rates (JSON API)](https://nbg.gov.ge/gw/api/ct/monetarypolicy/currencies/en/json) - The NBG's official lari exchange rates for ~40 currencies as a JSON endpoint (rate, change, quantity, valid-from date), optionally by date. `custom terms` · 🟢 no key
- [National Bank of Moldova official exchange rates (daily XML)](https://www.bnm.md/en/content/official-exchange-rates) - The NBM's official Moldovan leu rates for all quoted currencies, as a web table and as a dated XML file (one URL parameter per date). Signal Lab links only; the link… `custom terms` · 🟢 no key
- [National Bank of the Kyrgyz Republic daily exchange rates (XML)](https://www.nbkr.kg/XML/daily.xml) - The NBKR's official som rates for the main currencies (USD, EUR, CNY, KZT, RUB) as a small daily XML file; the file is dated for the day the rates apply, which is… `custom terms` · 🟢 no key
- [NCUA Call Report quarterly data (US credit union financials, ZIP of CSV files)](https://ncua.gov/analysis/credit-union-corporate-call-report-data/quarterly-data) - NCUA's quarterly ZIP files of the 5300 Call Report for every federally insured US credit union: balance sheet, income statement, loans and delinquencies, investments… `custom terms` · 🟢 no key
- [NYSE Group consolidated short interest](https://ftp.nyse.com/NYSEGroupConsolidatedShortInterest/) - Exchange-level totals only, not per-security short interest: the Oct 26, 2026 file had four rows (NYSE, NYSE American, NYSE Arca, NYSE Group) for the Oct 15, 2026… `provider terms` · 🟢 no key
- [NYSE Group daily short sale volume files](https://ftp.nyse.com/ShortData/) - Per-exchange daily files under ShortData/&lt;exchange&gt;shvol/, with year folders (NYSEshvol from 2009) and a current/ folder of recent days (NYSEshvol20261102 to 20261104 on… `provider terms` · 🟢 no key
- [NYSE Group daily symbol mapping files](https://ftp.nyse.com/NYSESymbolMapping/) - Current trading day only in each folder (NYSESymbolMapping held NYSESymbolMapping_20261105.txt/.xml on Nov 5, 2026, about 13,300 rows); no history archive was seen in… `provider terms` · 🟢 no key
- [NYSE Group LULD circuit breaker files](https://ftp.nyse.com/NYSEGroupLULDCircuitBreakers/) - Month folders by year from January 2015 to 2026 plus a current/ folder of recent days (files for Nov 2 to Nov 4, 2026 on Nov 5, 2026). The Nov 4, 2026 file had six… `provider terms` · 🟢 no key
- [NYSE Group SSR circuit breaker files](https://ftp.nyse.com/NYSEGroupSSRCircuitBreakers/) - Year folders from 2015 to 2026 plus a current/ folder of recent days (files for Nov 2 to Nov 4, 2026 on Nov 5, 2026). The Nov 4, 2026 file listed 182 triggers. `provider terms` · 🟢 no key
- [NYSE index options settlement price files](https://ftp.nyse.com/IndexOptions_SettlementPx/) - Daily files from May 11, 2026 (2026/05 folder) to Nov 5, 2026 (checked Nov 5, 2026); five index rows per file. `provider terms` · 🟢 no key
- [NYSE MEF Public listing events JSON](https://ftp.nyse.com/MEF_Public/mef_public.json) - One current snapshot, not a history: the file held 14 events on Nov 5, 2026 (7 new-listing, 4 new-listed-bond, 1 suspend, 1 stock-split, 1 reverse-stock-split), with no… `provider terms` · 🟢 no key
- [SEC Fails-to-Deliver Data (CNS fails per US equity security, twice monthly)](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data) - Settlement-system data, not filings: unlike the other SEC data sets, which flatten company or fund filings, these half-month ZIP text files give the aggregate… `custom terms` · 🟢 no key
- [SEC Form 13F Data Sets (institutional investment managers' quarterly US equity holdings)](https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets) - Institutional managers' quarter-end positions from Form 13F: unlike the N-PORT data sets, which hold registered funds' full portfolios, these flatten the 13F information… `custom terms` · 🟢 no key
- [SEC Form D Data Sets (exempt private offerings under Regulation D, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/form-d-data-sets) - Exempt private placements: unlike the Regulation A data sets, which cover SEC-qualified small public offerings, these quarterly ZIPs hold Form D notices under Rule 504… `custom terms` · 🟢 no key
- [SEC Form N-CEN Data Sets (annual census reports of registered funds, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/form-n-cen-data-sets) - Funds' annual operational census, not their holdings: unlike the N-PORT data sets, these quarterly ZIPs hold Form N-CEN annual reports (fund and adviser identifiers… `custom terms` · 🟢 no key
- [SEC Form N-MFP Data Sets (money market fund portfolios, monthly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/dera-form-n-mfp-data-sets) - Money market funds only, monthly: unlike the N-PORT data sets (mutual funds and ETFs), these ZIPs hold Form N-MFP filings: each US money market fund's holdings (issuer… `custom terms` · 🟢 no key
- [SEC Form N-PORT Data Sets (registered funds' portfolio holdings, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/form-n-port-data-sets) - Mutual fund and ETF portfolios from Form N-PORT: unlike the N-MFP data sets, which cover only money market funds, these quarterly ZIPs hold the public portions of N-PORT… `custom terms` · 🟢 no key
- [SEC Insider Transactions Data Sets (Forms 3, 4 and 5, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets) - Company insiders' own trades and holdings, not institutions': unlike the 13F data sets, these quarterly ZIPs cover Forms 3, 4 and 5 filed by officers, directors and 10%… `custom terms` · 🟢 no key
- [SEC Investment Adviser Information Reports (Form ADV data for registered and exempt reporting advisers, monthly)](https://www.sec.gov/data-research/sec-markets-data/information-about-registered-investment-advisers-exempt-reporting-advisers) - The advisory firms, not the funds: unlike the N-CEN data sets, which describe registered funds, these monthly ZIP spreadsheets carry Form ADV Part 1 data for… `custom terms` · 🟢 no key
- [SEC Regulation A Data Sets (Forms 1-A, 1-K and 1-Z, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/regulation-data-sets) - SEC-qualified small public offerings: unlike the Form D data sets (exempt private placements), these quarterly ZIPs hold Regulation A offering statements and reports on… `custom terms` · 🟢 no key
- [Swiss National Bank data portal (exchange rates, interest rates and yields, cube API)](https://data.snb.ch/en) - The SNB's statistical data portal: Swiss franc exchange rates (monthly cube devkum back to 1914, daily rates), SNB policy and money-market rates, Confederation bond… `custom terms` · 🟢 no key
- [TAIFEX futures tick-by-tick trades, latest trading day (open-data CSV)](https://data.gov.tw/dataset/20668) - Every futures trade (tick-by-tick: date, product, expiry, time, price, volume) from the latest trading day as one CSV on Taiwan's government open-data platform… `OGDL-Taiwan-1.0` · 🟢 no key
- [Taipei Exchange (TPEx) OpenAPI: OTC-market daily closing quotes and market data](https://www.tpex.org.tw/openapi/) - TPEx's free, keyless OpenAPI for Taiwan's OTC (GreTai) market: the latest day's closing quotes for every OTC stock, ETF and ETN, plus institutional trading, margin… `OGDL-Taiwan-1.0` · 🟢 no key
- [Taiwan Futures Exchange (TAIFEX) OpenAPI: daily futures and options market reports](https://openapi.taifex.com.tw/) - TAIFEX's free, keyless OpenAPI and open-data CSVs: the latest day's futures and options reports (open, high, low, last, settlement, volume, open interest, best bid/ask… `OGDL-Taiwan-1.0` · 🟢 no key
- [Taiwan Stock Exchange (TWSE) OpenAPI: daily trading for all listed stocks, indices and market statistics](https://openapi.twse.com.tw/) - TWSE's free, keyless OpenAPI (JSON, swagger documented): the latest day's open/high/low/close, volume and value for every listed stock and ETF, plus indices, P/E and… `OGDL-Taiwan-1.0` · 🟢 no key
- [TDCC OpenAPI: bond holdings by holder type (債券持有對象分析: individuals, institutions, dealers, custodians)](https://openapi.tdcc.com.tw/swagger-ui/index.html) - TDCC's free JSON OpenAPI for who holds Taiwan bonds: outstanding balance per bond and the share held by individuals, institutions, dealers, custodian banks and others. `OGDL-Taiwan-1.0` · 🟢 no key
- [TDCC OpenAPI: secondary-market ABCP quotes by tenor (次級市場-ABCP: asset-backed commercial paper buy/sell sub-totals, 20 to 365 days)](https://openapi.tdcc.com.tw/swagger-ui/index.html) - TDCC's free JSON OpenAPI for secondary-market asset-backed commercial paper: buy and sell sub-totals by tenor bucket (20 to 365 days) with the latest quote time. `OGDL-Taiwan-1.0` · 🟢 no key
- [TDCC OpenAPI: shareholding distribution by holding tier for every Taiwan-listed security (集保戶股權分散表)](https://openapi.tdcc.com.tw/swagger-ui/index.html) - TDCC's free JSON OpenAPI for the shareholding distribution table: for each security code, how many holders and shares sit in each holding-size tier and what share of… `OGDL-Taiwan-1.0` · 🟢 no key
- [Tesouro Direto bond prices and rates, daily history (Tesouro Transparente open data)](https://www.tesourotransparente.gov.br/ckan/dataset/taxas-dos-titulos-ofertados-pelo-tesouro-direto) - Brazil's National Treasury open data: daily buy and sell rates and unit prices for every Tesouro Direto retail government bond (Selic, Prefixado, IPCA+ and others) since… `ODbL-1.0` · 🟢 no key
- [Tiingo](https://www.tiingo.com) - 80,000+ tickers: US equities, ETFs, mutual funds and Chinese A-shares (NYSE, NASDAQ, NYSE Arca, NYSE American, Cboe, IEX, OTC, Shanghai, Shenzhen); end-of-day history… `provider terms` · 🔑 free key · freemium
- [Twelve Data](https://twelvedata.com) - Markets by plan: 85 (Ultra), 76 (Pro), 27 (Grow), 3 (free Basic). The free Basic plan card lists real-time US equities and ETFs, real-time forex and real-time crypto… `provider terms` · 🔑 free key · freemium
- [U.S. Treasury daily interest rates: par yield curve, real yield curve, bill rates and long-term rates (CSV/XML)](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve) - Treasury's official daily interest-rate tables: the par yield curve (1-month to 30-year CMT), par real yield curve, bill rates, long-term and real long-term rates, by… `custom terms` · 🟢 no key
- [Yahoo Finance](https://finance.yahoo.com) - Quotes, charts and historical data for stocks and indices on many US and international exchanges, plus US futures (CME, CBOT, NYMEX, COMEX, ICE), currency rates and… `provider terms` · 🟢 no key · unofficial

### Fundamentals and filings

- [Brønnøysund Register Centre: Regnskapsregisteret API (Norwegian annual-accounts key figures)](https://www.brreg.no/bruke-data-fra-bronnoysundregistrene/datasett-og-api/arsregnskapsdata/) - Brreg's keyless JSON API (OpenAPI documented) with key figures from Norwegian companies' filed annual accounts for the last three years, looked up by organisation… `custom terms` · 🟢 no key
- [Companies House Accounts Data Product (daily and monthly iXBRL company accounts)](https://download.companieshouse.gov.uk/en_accountsdata.html) - Free daily ZIPs (Tuesday to Saturday) and a monthly ZIP of the iXBRL and XBRL accounts filed electronically at Companies House: balance sheets, profit and loss and notes… `custom terms` · 🟢 no key
- [Companies Registration Office (Ireland): financial statements filing index (open data, CC BY 4.0)](https://opendata.cro.ie/dataset/financial-statements) - CSV files, one per year (2022 to 2024), indexing the financial statements filed with Ireland's CRO: file name, company number and name, submission number, received and… `CC-BY-4.0` · 🟢 no key
- [Estonian e-Business Register: annual-report key indicators open data (balance sheet and income items per company)](https://avaandmed.ariregister.rik.ee/en/downloading-open-data) - CSV files from Estonia's business register with key figures from every annual report filed for recent years: cash, current and non-current assets, total assets… `CC-BY-4.0` · 🟢 no key
- [filings.xbrl.org (XBRL International): ESEF and UKSEF annual-report filings index and JSON API](https://filings.xbrl.org/) - XBRL International's free repository of Inline XBRL annual financial reports filed under the EU's ESEF mandate (listed issuers in 30 European countries), the UK's UKSEF… `custom terms` · 🟢 no key
- [Financial Modeling Prep](https://site.financialmodelingprep.com) - Paid plans: US stocks (Starter), plus UK and Canada (Premium), global (Ultimate); also forex, crypto, financial statements, analyst estimates and economic data. `provider terms` · 🔑 free key · freemium
- [Latvian Register of Enterprises: annual-report financial data (open data, CC0)](https://data.gov.lv/dati/lv/dataset/gada-parskatu-finansu-dati) - Daily-updated open data from Latvia's Register of Enterprises with financial-statement data from annual reports of companies, consolidated groups, associations… `CC0-1.0` · 🟢 no key
- [SEC Business Development Company (BDC) Data Sets (schedules of investments and financials, monthly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/bdc-data-sets) - Business development companies only, holding by holding: unlike the Financial Statement Data Sets, which hold only the face financials of all filers, these monthly ZIPs… `custom terms` · 🟢 no key
- [SEC company tickers and CIK mapping files (company_tickers.json, exchange and mutual fund variants)](https://www.sec.gov/files/company_tickers.json) - A ticker-to-CIK lookup, not a filing list: unlike the EDGAR full-index files, these small JSON files map tickers to EDGAR Central Index Keys (CIK) and conformed company… `custom terms` · 🟢 no key
- [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) - Submissions API: filing history for every EDGAR filer, with metadata such as names, tickers and exchanges. `custom terms` · 🟢 no key
- [SEC EDGAR full-index and daily-index files (every filing's form type, company, CIK, date and path)](https://www.sec.gov/Archives/edgar/full-index/) - A list of filings, not their contents or a ticker map: unlike the ticker/CIK files, these plain-text and JSON index files list every EDGAR filing since 1993 (company… `custom terms` · 🟢 no key
- [SEC Financial Statement and Notes Data Sets (all XBRL facts incl. footnotes, monthly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/financial-statement-notes-data-sets) - Every XBRL fact including the notes, monthly: unlike the face-statement-only Financial Statement Data Sets, these ZIPs carry all tagged values in EDGAR financial… `custom terms` · 🟢 no key
- [SEC Financial Statement Data Sets (XBRL face financials of all EDGAR filers, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/financial-statement-data-sets) - Face financial statements only, quarterly: unlike the larger Financial Statement and Notes Data Sets, these ZIPs hold just the balance sheet, income statement and… `custom terms` · 🟢 no key
- [SEC Form 13F Data Sets (institutional investment managers' quarterly US equity holdings)](https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets) - Institutional managers' quarter-end positions from Form 13F: unlike the N-PORT data sets, which hold registered funds' full portfolios, these flatten the 13F information… `custom terms` · 🟢 no key
- [SEC Form D Data Sets (exempt private offerings under Regulation D, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/form-d-data-sets) - Exempt private placements: unlike the Regulation A data sets, which cover SEC-qualified small public offerings, these quarterly ZIPs hold Form D notices under Rule 504… `custom terms` · 🟢 no key
- [SEC Form N-CEN Data Sets (annual census reports of registered funds, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/form-n-cen-data-sets) - Funds' annual operational census, not their holdings: unlike the N-PORT data sets, these quarterly ZIPs hold Form N-CEN annual reports (fund and adviser identifiers… `custom terms` · 🟢 no key
- [SEC Form N-MFP Data Sets (money market fund portfolios, monthly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/dera-form-n-mfp-data-sets) - Money market funds only, monthly: unlike the N-PORT data sets (mutual funds and ETFs), these ZIPs hold Form N-MFP filings: each US money market fund's holdings (issuer… `custom terms` · 🟢 no key
- [SEC Form N-PORT Data Sets (registered funds' portfolio holdings, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/form-n-port-data-sets) - Mutual fund and ETF portfolios from Form N-PORT: unlike the N-MFP data sets, which cover only money market funds, these quarterly ZIPs hold the public portions of N-PORT… `custom terms` · 🟢 no key
- [SEC Insider Transactions Data Sets (Forms 3, 4 and 5, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets) - Company insiders' own trades and holdings, not institutions': unlike the 13F data sets, these quarterly ZIPs cover Forms 3, 4 and 5 filed by officers, directors and 10%… `custom terms` · 🟢 no key
- [SEC Mutual Fund Prospectus Risk/Return Summary Data Sets (fees, expenses and returns from fund prospectuses)](https://www.sec.gov/data-research/sec-markets-data/mutual-fund-prospectus-riskreturn-summary-data-sets) - What mutual funds charge and how they performed, not what they hold: unlike the N-PORT holdings data sets, these ZIPs carry the XBRL risk/return summary from fund… `custom terms` · 🟢 no key
- [SEC Regulation A Data Sets (Forms 1-A, 1-K and 1-Z, quarterly ZIPs)](https://www.sec.gov/data-research/sec-markets-data/regulation-data-sets) - SEC-qualified small public offerings: unlike the Form D data sets (exempt private placements), these quarterly ZIPs hold Regulation A offering statements and reports on… `custom terms` · 🟢 no key
- [SimFin](https://www.simfin.com) - About 5,000 companies, mostly US (the pricing page lists '5,000 US Stocks'); financial statements, 7,000+ financial metrics and daily share prices. `provider terms` · 🔑 free key · freemium
- [Slovak Register of Financial Statements (RÚZ) Open API (financial statements and annual reports, CC0)](https://www.registeruz.sk/cruz-public/home/api) - Keyless JSON API from Slovakia's register of financial statements: lists of reporting entities, financial statements, statement tables and annual reports changed since a… `CC0-1.0` · 🟢 no key

### Alternative and academic data

- [Kaggle Datasets](https://www.kaggle.com/datasets) - Community-uploaded datasets in many formats (CSV, JSON, SQLite, BigQuery and more). What's covered, how far back and how often it's updated depend on each dataset; some… `provider terms` · 🔑 free key
- [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) - US and international factor returns (Fama/French 3- and 5-factor, momentum, short- and long-term reversal) and research portfolios sorted on size, value, profitability… `custom terms` · 🟢 no key
- [Nasdaq Data Link](https://data.nasdaq.com) - Curated catalog of financial, economic and alternative data products from 21 listed publishers, 14 of them Nasdaq-branded (others include Quandl, Sharadar, CB Insights… `provider terms` · 🔑 free key · freemium
- [Wikimedia Pageviews](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/) - Page views for Wikimedia projects (Wikipedia has over 300 language editions, plus Wiktionary, Commons and others). Per-article views: daily or monthly only, from Jul 1… `CC0-1.0` · 🟢 no key

### Central banks, macro and public finance: featured

A hand-picked start. Much more in [Money flows](lists/money-flows.md) and [Global macro](lists/global-macro.md).

- [FRED (Federal Reserve Economic Data)](https://fred.stlouisfed.org) - More than 800,000 US and international economic data series from over 100 sources, covering banking, prices, employment, population, exchange rates, GDP, interest rates… `provider terms` · 🔑 free key
- [ECB Data Portal API (SDMX)](https://data.ecb.europa.eu/help/api/overview) - ECB Data Portal series with history, frequency and revision behavior set per dataflow. `custom terms` · 🟢 no key
- [BIS Data Portal SDMX API](https://data.bis.org/help/api) - Coverage is international, but countries, history and frequency vary by dataflow from daily through annual series. `provider terms` · 🟢 no key
- [Bank of England Database (IADB)](https://www.bankofengland.co.uk/boeapps/database/) - UK central-bank and monetary statistics with frequency and history varying by series. `OGL-UK-3.0` · 🟢 no key
- [World Bank Open Data](https://data.worldbank.org) - Nearly 16,000 time-series indicators from 45+ databases, including World Development Indicators (1,400 indicators for 217 economies and 40+ country groups); many series… `custom terms` · 🟢 no key
- [U.S. Treasury Fiscal Data API](https://fiscaldata.treasury.gov/api-documentation/) - U.S. federal finances across 188 listed API endpoints (Treasury's live metadata, Nov 4, 2026). Daily: Debt to the Penny (total public debt outstanding, from Apr 1, 1993… `custom terms` · 🟢 no key
- [Eurostat API (EU statistics)](https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access/api-getting-started/api) - EU, euro-area, EFTA, candidate-country and selected external-country statistics across thousands of multidimensional datasets. `custom terms` · 🟢 no key
- [U.S. Bureau of Labor Statistics (BLS) Public Data API](https://www.bls.gov/developers/) - CPI, PPI, unemployment, payrolls, productivity, wages; US national and regional data; historical coverage varies by series (CPI from 1913, employment from 1939) `custom terms` · 🟡 no key for part
- [EIA Open Data](https://www.eia.gov/opendata/) - U.S. energy statistics, about 2 million series per EIA's docs: electricity (including hourly Balancing Authority data), natural gas (including prices and weekly… `custom terms` · 🔑 free key
- [New York Fed Markets Data API](https://markets.newyorkfed.org/static/docs/markets-api.html) - Coverage centers on U.S. dollar funding markets and Federal Reserve Bank of New York market operations, while available history and publication frequency vary by… `provider terms` · 🟢 no key
- [FDIC BankFind Suite API and Bulk Data](https://banks.data.fdic.gov/docs/) - Coverage is centered on FDIC-insured U.S. institutions and branches, with current and historical structure, failure, Summary of Deposits and quarterly financial records. `provider terms` · 🟢 no key
- [UN Comtrade (free public preview and basic API)](https://comtradeplus.un.org/) - Global official trade statistics, monthly and yearly, by HS code, including China–Russia and China–Mongolia bilateral flows. `provider terms` · 🟡 no key for part · freemium
- [US Census Bureau Data API](https://www.census.gov/data/developers.html) - The Terms of Service page describes permitted use: "You may use the Census Bureau API to develop a service or service to search, display, analyze, retrieve, view and… `provider terms` · 🔑 free key
- [Our World in Data chart data API](https://ourworldindata.org/) - Country/region-year indicators across health, population, energy, conflict, economy and environment topics, with history that varies by indicator. `custom terms` · 🟢 no key

### Quant tooling, models and agent recipes

Open-source libraries and published models that pair well with the data above. Licences vary; several are copyleft or have usage conditions, so check before building on them.

**Agent Framework**

- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) - Tool: agent framework, autonomous. `custom terms` · 🟢 no key · open source
- [Coinbase for Agents](https://docs.cdp.coinbase.com/coinbase-for-agents/overview) - Tool: agent framework, crypto, blockchain. `MIT` · 🔑 free sign-up · open source
- [CrewAI](https://crewai.com) - Tool: agent framework, multi agent. `MIT` · 🟢 no key · open source
- [LangChain](https://www.langchain.com) - Tool: agent framework, llm. `MIT` · 🟢 no key · open source

**Automation**

- [Crypto Price Alert Bot]() - Starter Kit. `licence unclear` · 🟢 no key

**Backtesting**

- [Backtrader](https://www.backtrader.com) - Tool: backtesting, trading. `GPL-3.0-or-later` · 🟢 no key · open source
- [QuantConnect](https://www.quantconnect.com) - Tool: backtesting, algorithmic trading, cloud. `provider terms` · 🔑 free sign-up · freemium
- [vectorbt](https://github.com/polakowo/vectorbt) - Tool: backtesting, vectorized. `custom terms` · 🟢 no key
- [Zipline Reloaded](https://github.com/stefan-jansen/zipline-reloaded) - Tool: backtesting, trading. `Apache-2.0` · 🟢 no key · open source

**Data**

- [Financial News Aggregator]() - Starter Kit. `licence unclear` · 🟢 no key

**Data Pipeline**

- [Apache Airflow](https://airflow.apache.org) - Tool: data pipeline, orchestration. `Apache-2.0` · 🟢 no key · open source
- [CCXT](https://github.com/ccxt/ccxt) - Tool: crypto, trading, data pipeline. `MIT` · 🟢 no key · open source
- [DVC](https://dvc.org) - Tool: data pipeline, version control. `Apache-2.0` · 🟢 no key · open source
- [NumPy](https://numpy.org) - Tool: data pipeline, numerical. `BSD-3-Clause` · 🟢 no key · open source
- [OpenBB](https://github.com/openbq-org/OpenBB) - Tool: data pipeline, terminal, market data. `Apache-2.0` · 🟢 no key · open source
- [Pandas](https://pandas.pydata.org) - Tool: data pipeline, analysis. `BSD-3-Clause` · 🟢 no key · open source
- [Prefect](https://www.prefect.io) - Tool: data pipeline, orchestration. `Apache-2.0` · 🟢 no key · open source

**Deep Learning**

- [PyTorch](https://pytorch.org) - Tool: deep learning, neural networks. `BSD-3-Clause` · 🟢 no key · open source

**Derivatives**

- [Deep Hedging: Hedging Derivatives with Reinforcement Learning](https://arxiv.org/abs/1802.03042) - Model: derivatives, reinforcement learning. `custom terms` · 🟢 no key

**Factor Investing**

- [Empirical Asset Pricing via Machine Learning](https://doi.org/10.1093/rfs/hhaa009) - Model: factor research, machine learning. `custom terms` · 🟢 no key

**Financial Analysis**

- [Earnings Summary Agent]() - Recipe. `licence unclear` · 🟢 no key

**Forecasting**

- [Chronos / Chronos-2 (Amazon Science)](https://arxiv.org/abs/2403.07815) - Model: forecasting, foundation models. `custom terms` · 🟢 no key
- [Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting](https://arxiv.org/abs/2012.07436) - Model: forecasting, transformers. `custom terms` · 🟢 no key
- [N-BEATS: Neural Basis Expansion Analysis for Time Series](https://arxiv.org/abs/1905.10437) - Model: forecasting, deep learning. `custom terms` · 🟢 no key
- [Prophet](https://github.com/meta/prophet) - Tool: forecasting, time series. `MIT` · 🟢 no key · open source
- [StatsForecast](https://github.com/Nixtla/statsforecast) - Tool: forecasting, time series. `Apache-2.0` · 🟢 no key · open source
- [Temporal Fusion Transformer for Interpretable Multi-horizon Forecasting](https://arxiv.org/abs/1912.09363) - Model: forecasting, deep learning, attention. `custom terms` · 🟢 no key
- [TimesFM: A Decoder-Only Foundation Model for Time-Series Forecasting](https://arxiv.org/abs/2310.10688) - Model: forecasting, foundation models. `custom terms` · 🟢 no key

**MLOps**

- [MLflow](https://mlflow.org) - Tool: mlops, experiment tracking. `Apache-2.0` · 🟢 no key · open source

**Machine Learning**

- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) - Tool: machine learning, reinforcement learning, trading. `MIT` · 🟢 no key · open source
- [Microsoft Qlib](https://github.com/microsoft/qlib) - Tool: machine learning, quantitative, forecasting. `MIT` · 🟢 no key · open source
- [Scikit-learn](https://scikit-learn.org) - Tool: machine learning, modeling. `BSD-3-Clause` · 🟢 no key · open source
- [XGBoost](https://xgboost.readthedocs.io/en/stable/) - Tool: machine learning, boosting. `Apache-2.0` · 🟢 no key · open source

**Monitoring**

- [Form 4 Filings Monitor]() - Recipe. `licence unclear` · 🟢 no key
- [SEC Filing Alert Agent]() - Recipe. `licence unclear` · 🟢 no key

**NLP**

- [FinBERT](https://huggingface.co/ProsusAI/finbert) - Tool: nlp, sentiment, financial text. `CC-BY-NC-SA-4.0` · 🟢 no key
- [FinGPT: Open-Source Financial LLMs](https://arxiv.org/abs/2306.06031) - Model: llm, financial text. `custom terms` · 🟢 no key

**Portfolio Management**

- [Portfolio Health Check Agent]() - Recipe. `licence unclear` · 🟢 no key
- [Portfolio Rebalancing Tool]() - Starter Kit. `licence unclear` · 🟢 no key

**Quant**

- [Signal Backtesting Engine]() - Starter Kit. `licence unclear` · 🟢 no key

**Research**

- [Factor Backtest Agent]() - Recipe. `licence unclear` · 🟢 no key

**Risk Management**

- [Tail-GAN: Learning to Simulate Tail Risk Scenarios](https://arxiv.org/abs/2203.01664) - Model: simulation, generative models. `custom terms` · 🟢 no key

**Sentiment Analysis**

- [News Sentiment Agent]() - Recipe. `licence unclear` · 🟢 no key

**Technical Analysis**

- [TA-Lib](https://ta-lib.org) - Tool: technical analysis, indicators. `BSD-2-Clause` · 🟢 no key · open source

**Trading**

- [Agentic Trading Guardrails Agent]() - Recipe. `licence unclear` · 🟢 no key
- [Crypto Price Alert Agent]() - Recipe. `licence unclear` · 🟢 no key
- [Option Flow Alert Agent]() - Recipe. `licence unclear` · 🟢 no key

**Visualization**

- [Dash](https://dash.plotly.com) - Tool: visualization, dashboards. `MIT` · 🟢 no key · open source
- [Plotly](https://plotly.com) - Tool: visualization, charting. `MIT` · 🟢 no key · open source
- [Real-Time Trading Dashboard]() - Starter Kit. `licence unclear` · 🟢 no key
- [Streamlit](https://streamlit.io) - Tool: visualization, dashboards. `Apache-2.0` · 🟢 no key · open source

The full finance list, including every tool and model, is in [lists/finance-and-markets.md](lists/finance-and-markets.md).

## Browse every topic

- [Finance and markets](lists/finance-and-markets.md): Market data, filings, crypto, alternative data, plus tools, models and agent recipes for quant work.
- [Money flows](lists/money-flows.md): Central banks, payments, public finance, trade and capital flows.
- [Global macro](lists/global-macro.md): National statistics offices, economic indicators and cross-country datasets.
- [Research and grey literature](lists/research.md): Working papers, reports and open research sources.
- [Energy](lists/energy.md): Oil, gas, power, renewables and emissions.
- [Agriculture and food](lists/agriculture-and-food.md): Crops, food prices, fisheries and supply.
- [Transport and shipping](lists/transport-and-shipping.md): Ports, vessels, freight, aviation and public transport.
- [Weather and climate](lists/weather.md): Forecasts, observations and climate records.
- [Open-source intelligence (public records)](lists/osint.md): Public-interest and geographic open data.
- [Cyber threat](lists/cyber-threat.md): Open threat-intelligence feeds and vulnerability data.
- [News and RSS](lists/news-and-rss.md): Open news feeds and press releases.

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
