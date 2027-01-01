#!/usr/bin/env python3
"""The old address of the AurisPEQ site, kept online because released apps link to its pages.

Every page sends the visitor to the same page on https://aurispeq.app, whose sources are on the
branch `redesign`. Never rename or remove these files. GitHub Pages cannot answer with a real
redirect, hence the refresh tag, and a link for browsers that ignore it.
"""
import pathlib

SITE = "https://aurispeq.app"
MOVED = {
    "en": "This page has moved to",
    "it": "Questa pagina si è spostata su",
    "de": "Diese Seite ist umgezogen nach",
    "fr": "Cette page a été déplacée vers",
    "es": "Esta página se ha trasladado a",
    "ja": "このページは移転しました：",
}


def page(lang, path):
    url = f"{SITE}/{path}"
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AurisPEQ</title><link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0; url={url}">
<style>:root{{color-scheme:light dark}}body{{font:17px/1.5 system-ui;margin:3rem 1.5rem}}</style></head>
<body><p>{MOVED[lang]} <a href="{url}">aurispeq.app</a></p></body></html>
"""


root = pathlib.Path(__file__).resolve().parent
(root / "index.html").write_text(page("en", ""))
for lang in MOVED:
    for name in ("support", "privacy"):
        (root / lang / f"{name}.html").write_text(page(lang, f"{lang}/{name}.html"))
