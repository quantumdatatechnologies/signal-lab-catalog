#!/usr/bin/env python3
"""Build the browsable README and the per-topic lists in lists/ from data/catalog.json.

Standard library only. Called by scripts/refresh.py after the daily data refresh, and runnable on its own:
    python3 scripts/build_lists.py            # rebuild README.md and lists/ from the local data/catalog.json
    python3 scripts/build_lists.py --check    # exit 1 if README.md or lists/ are out of date (no writes)

The README prose lives in scripts/README.template.md. Do not edit README.md or lists/ by hand.
Nothing here hard-codes the number of catalog entries.
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DATA = os.path.join(ROOT, "data", "catalog.json")
TEMPLATE = os.path.join(ROOT, "scripts", "README.template.md")
LISTS = os.path.join(ROOT, "lists")
REPO_URL = "https://github.com/quantumdatatechnologies/signal-lab-catalog"

# Kept out of these lists on purpose: crime and policing, race and ethnicity, and person-level records
# (named people in registers, sanctions lists, parliamentarians, laureates and similar). The catalog on the
# site may describe such sources with care; this list does not promote them.
EXCLUDE = re.compile(
    r"\b(crimes?|criminal\w*|police|policing|homicides?|victimi[sz]ation|victims?|offen[cd]\w*|arrests?|inmates?"
    r"|prisons?|prisoners?|incarcerat\w*|race|races|racial\w*|ethnic\w*|religio\w*"
    r"|sanctions?|sanctioned|beneficial owners?|laureates?|MSP records|parliamentary name|top managers"
    r"|(?:name|names|named) (?:individuals|persons|people)|private persons|officers \(as published)\b",
    re.I)

# (file slug, page title, intro, domains) in the order shown in the README.
TOPICS = [
    ("finance-and-markets", "Finance and markets", "Market data, filings, crypto, alternative data, plus tools, models and agent recipes for quant work.", ["Financial"]),
    ("money-flows", "Money flows", "Central banks, payments, public finance, trade and capital flows.", ["Money Flows"]),
    ("global-macro", "Global macro", "National statistics offices, economic indicators and cross-country datasets.", ["Global Macro"]),
    ("research", "Research and grey literature", "Working papers, reports and open research sources.", ["Research & Grey Literature"]),
    ("energy", "Energy", "Oil, gas, power, renewables and emissions.", ["Energy"]),
    ("agriculture-and-food", "Agriculture and food", "Crops, food prices, fisheries and supply.", ["Agriculture & Food"]),
    ("transport-and-shipping", "Transport and shipping", "Ports, vessels, freight, aviation and public transport.", ["Transport & Shipping"]),
    ("weather", "Weather and climate", "Forecasts, observations and climate records.", ["Weather"]),
    ("osint", "Open-source intelligence (public records)", "Public-interest and geographic open data.", ["OSINT"]),
    ("cyber-threat", "Cyber threat", "Open threat-intelligence feeds and vulnerability data.", ["Cyber Threat"]),
    ("news-and-rss", "News and RSS", "Open news feeds and press releases.", ["News & RSS"]),
]

# Sections shown in full or in part on the README front page (finance first).
FEATURED_MACRO = ["fred", "ecb-data-portal", "bis-data-portal", "boe-database", "world-bank", "us-treasury-fiscal-data",
                  "eurostat", "bls-public-data", "eia-open-data", "ny-fed-markets-data-api", "fdic-bankfind-suite",
                  "un-comtrade-api", "us-census-data-api", "our-world-in-data-chart-api"]
CODE_CATEGORIES = {"Backtesting", "Data Pipeline", "Machine Learning", "Deep Learning", "Forecasting", "NLP", "Quant",
                   "Technical Analysis", "Portfolio Management", "Risk Management", "Factor Investing", "Derivatives",
                   "Visualization", "Trading", "Financial Analysis", "Sentiment Analysis", "Monitoring", "Automation",
                   "Research", "Agent Framework", "MLOps", "Data"}
CODE_TYPES = {"Tool", "Model", "Recipe", "Starter Kit"}


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def excluded(e):
    return bool(EXCLUDE.search(" ".join([e.get("name", ""), e.get("description", ""), e.get("tasks", ""),
                                         e.get("licence_note", "")])))


def esc_text(s):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s.replace("\\", "\\\\").replace("<", "&lt;").replace(">", "&gt;").replace("[", "\\[").replace("]", "\\]").replace("|", "\\|")


def esc_url(u):
    return (u or "").strip().replace(" ", "%20").replace("(", "%28").replace(")", "%29").replace("<", "%3C").replace(">", "%3E")


ABBREV = {"u.s", "u.k", "e.g", "i.e", "st", "no", "vs", "inc", "ltd", "co", "corp", "dr", "mr", "ms", "etc", "approx", "u.n", "e.u"}


def first_sentence(d):
    for m in re.finditer(r"([A-Za-z.]+)[.!?](?=\s+[A-Z\"'(]|$)", d):
        word = m.group(1).lower().strip(".")
        if m.group(0)[-1] == "." and (word in ABBREV or len(word) == 1):
            continue
        return d[:m.end()]
    return d


def one_line(e, limit=170):
    d = re.sub(r"\s+", " ", e.get("description") or "").strip()
    if d:
        d = first_sentence(d)
    else:
        tasks = [t.strip().replace("-", " ") for t in (e.get("tasks") or "").split(";") if t.strip()]
        d = "%s: %s." % (e.get("type", "Source"), ", ".join(tasks[:4])) if tasks else "%s." % e.get("type", "Source")
    if len(d) > limit:
        d = d[:limit].rsplit(" ", 1)[0].rstrip(",;:( ") + "…"
    return d


def auth_label(a):
    a = (a or "").strip().lower()
    if a == "none":
        return "🟢 no key"
    if a.startswith("none"):
        return "🟡 no key for part"
    if "paid" in a:
        return "💳 paid"
    return "🔑 " + ("free key" if "key" in a or "token" in a else "free sign-up")


def licence_label(l):
    return {"Custom": "custom terms", "Provider terms": "provider terms", "unknown": "licence unclear", "": "licence unclear"}.get(l, l)


def line(e):
    bits = ["`%s`" % licence_label(e.get("licence", "")), auth_label(e.get("auth", ""))]
    if e.get("badge") in ("Freemium", "Open Source", "Unofficial"):
        bits.append(e["badge"].lower())
    return "- [%s](%s) - %s %s" % (esc_text(e["name"]), esc_url(e["url"]), esc_text(one_line(e)), " · ".join(bits))


def render_group(entries, level, group_key=None):
    out = []
    if group_key:
        groups = {}
        for e in entries:
            groups.setdefault(e.get(group_key) or "Other", []).append(e)
        for g in sorted(groups):
            out.append("%s %s\n" % ("#" * level, esc_text(g)))
            out.extend(line(e) for e in sorted(groups[g], key=lambda x: x["name"].lower()))
            out.append("")
    else:
        out.extend(line(e) for e in sorted(entries, key=lambda x: x["name"].lower()))
        out.append("")
    return "\n".join(out)


LEGEND = ("**Reading a line:** `licence` is the source's own licence or terms (read them before reuse) · "
          "🟢 no key needed · 🟡 no key for part of the access · 🔑 free key or sign-up. "
          "Every entry links to the provider; [Signal Lab](https://signal-lab.qdt.ai) holds the fine print, the daily check result and the measured score.")

FOOT = ("\n---\n\nGenerated daily from [`data/catalog.json`](../data/catalog.json) by `scripts/build_lists.py`; do not edit by hand. "
        "Listing is not endorsement, and nothing here is financial, investment, legal or tax advice. "
        "Each source keeps its own licence and terms. Missing a free source? See [CONTRIBUTING.md](../CONTRIBUTING.md).\n")


def build(entries):
    live = [e for e in entries if not excluded(e)]
    by_id = {e["id"]: e for e in live}
    files = {}
    topic_domains = set()
    for slug, title, intro, domains in TOPICS:
        topic_domains.update(domains)
        items = [e for e in live if e.get("domain") in domains]
        if not items:
            continue
        body = ["# %s\n" % title, intro + "\n", LEGEND + "\n", "[← Back to the README](../README.md)\n"]
        if slug == "finance-and-markets":
            data_items = [e for e in items if e.get("type") == "Dataset"]
            code_items = [e for e in items if e.get("type") != "Dataset"]
            body.append("## Data sources\n")
            body.append(render_group(data_items, 3, "category"))
            body.append("## Tools, models and agent recipes\n")
            body.append(render_group(code_items, 3, "category"))
        else:
            body.append(render_group(items, 2, "category" if len({e.get("category") for e in items}) > 1 else None))
        files["lists/%s.md" % slug] = "\n".join(body).rstrip("\n") + "\n" + FOOT
    # any domain not mapped yet still gets a page, so new domains never drop out
    for d in sorted({e.get("domain") for e in live if e.get("domain")} - topic_domains):
        items = [e for e in live if e.get("domain") == d]
        files["lists/%s.md" % slugify(d)] = "\n".join(["# %s\n" % esc_text(d), LEGEND + "\n", "[← Back to the README](../README.md)\n", render_group(items, 2)]).rstrip("\n") + "\n" + FOOT

    fin = [e for e in live if e.get("domain") == "Financial"]
    ds = [e for e in fin if e.get("type") == "Dataset"]
    pick = lambda cats: sorted([e for e in ds if e.get("category") in cats], key=lambda x: x["name"].lower())
    sec = []
    def add(title, items, note=""):
        if items:
            sec.append("### %s\n\n%s%s\n" % (title, (note + "\n\n") if note else "", "\n".join(line(e) for e in items)))
    add("Prices, FX and crypto", pick({"Market Data", "Crypto"}))
    add("Fundamentals and filings", sorted([e for e in ds if e.get("category") == "Fundamentals" or "filings" in (e.get("tasks") or "")],
                                           key=lambda x: x["name"].lower()))
    add("Alternative and academic data", pick({"Alternative Data", "Academic Data"}))
    macro = [by_id[i] for i in FEATURED_MACRO if i in by_id]
    add("Central banks, macro and public finance: featured", macro,
        "A hand-picked start. Much more in [Money flows](lists/money-flows.md) and [Global macro](lists/global-macro.md).")
    code = [e for e in fin if e.get("type") in CODE_TYPES and e.get("category") in CODE_CATEGORIES]
    if code:
        groups = {}
        for e in code:
            groups.setdefault(e["category"], []).append(e)
        sec.append("### Quant tooling, models and agent recipes\n\nOpen-source libraries and published models that pair well with the data above. Licences vary; several are copyleft or have usage conditions, so check before building on them.\n")
        for g in sorted(groups):
            sec.append("**%s**\n\n%s\n" % (esc_text(g), "\n".join(line(e) for e in sorted(groups[g], key=lambda x: x["name"].lower()))))
    finance_sections = "\n".join(sec).rstrip("\n")

    links = []
    for slug, title, intro, domains in TOPICS:
        if "lists/%s.md" % slug in files:
            links.append("- [%s](lists/%s.md): %s" % (title, slug, intro))
    for p in sorted(files):
        s = os.path.basename(p)[:-3]
        if s not in {t[0] for t in TOPICS}:
            links.append("- [%s](lists/%s.md)" % (s.replace("-", " ").title(), s))

    with open(TEMPLATE, encoding="utf-8") as f:
        tpl = f.read()
    files["README.md"] = tpl.replace("{{FINANCE_SECTIONS}}", finance_sections).replace("{{TOPIC_LINKS}}", "\n".join(links))
    return files, len(entries) - len(live)


def main():
    check = "--check" in sys.argv
    with open(DATA, encoding="utf-8") as f:
        entries = json.load(f)["entries"]
    files, skipped = build(entries)
    stale = []
    if os.path.isdir(LISTS):
        for n in os.listdir(LISTS):
            if n.endswith(".md") and "lists/" + n not in files:
                stale.append("lists/" + n)
    bad = []
    for rel, text in files.items():
        p = os.path.join(ROOT, rel)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != text:
            bad.append(rel)
            if not check:
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "w", encoding="utf-8") as f:
                    f.write(text)
    if not check:
        for rel in stale:
            os.remove(os.path.join(ROOT, rel))
    print("lists: %d files, %d entries left out by the content policy%s" % (len(files), skipped, "; out of date: " + ", ".join(bad + stale) if check and (bad or stale) else ""))
    if check and (bad or stale):
        sys.exit(1)


if __name__ == "__main__":
    main()
