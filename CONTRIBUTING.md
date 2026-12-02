# Contributing

Thanks for helping keep the catalog useful and accurate. If it is useful to you, a star on the repository helps others find it.

- **Suggest a free data source:** open a "Suggest a dataset" issue, or use the `suggest_source` tool on the MCP server, or email signal-lab@qdt.ai. Please include the provider URL, the licence or terms link, and whether a key or sign-up is needed.
- **Report a problem with an entry** (broken link, wrong licence, outdated limits): open a "Report a dataset problem" issue with the entry `id`, or email signal-lab@qdt.ai.
- **Code fixes** (examples, `scripts/refresh.py`): pull requests are welcome. Keep scripts standard-library only and run the examples against the live server before submitting.
- **Do not edit `data/`, `README.md` or `lists/` by hand.** `data/` is regenerated daily from the public MCP server, and the README and `lists/` are generated from it. Corrections to catalog content are made at the source after review. To change the README wording, edit `scripts/README.template.md`; to change how lists are built, edit `scripts/build_lists.py`, then run `python3 scripts/build_lists.py` and commit the result.
- **Out of scope for the lists:** crime and policing statistics, race and ethnicity data, and person-level records are left out.

Entries are reviewed before they are listed; we only list sources whose terms we have read. We do not accept sponsored or paid placements.

By contributing code you agree it is released under the MIT licence.
