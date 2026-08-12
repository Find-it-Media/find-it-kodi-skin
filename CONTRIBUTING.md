# Contributing

The skin is currently in its preview phase. Discuss broad navigation or
visual-system changes before implementing many window files, because shared
tokens and components should settle before screen expansion.

All contributions must:

- preserve remote-only navigation and an obvious visible focus state;
- reuse shared includes, variables, colours, and dimensions;
- provide fallbacks for missing artwork and optional metadata;
- avoid copied commercial UI assets or exact proprietary layouts;
- document licenses for every bundled font, icon, sound, or texture; and
- be tested at 1920x1080 plus a 4K-scaled Kodi interface.

Run the contract suite and build the exact installable archive before opening a
pull request:

```bash
python3 -m unittest discover -s tests -v
python3 tools/build_zip.py
unzip -t dist/skin.findit-*.zip
```

Keep screenshots free of account names, private libraries, manifest URLs, and
other personal data.
