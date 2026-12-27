#!/usr/bin/env python3
"""Assemble index.html from page_body.html.  Optional: --preview OUT.html writes a
body-only copy with CSS/JS inlined (used for the private Claude preview page)."""
import os, sys
import rep_pages
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)   # the site is the repository root
TITLE = "DBW WISCO | Diamond Blades, Concrete Saws and Core Bits"
# Where the store is served. Text-message link previews need a full address for the picture.
# Change this if the store moves to its own domain.
SITE_URL = "https://dbwwisco.com/"
DESC = "DBW WISCO supplies diamond blades, concrete saws and core bits from Wisconsin and ships nationwide. Choose your rep and send your order directly."
OG_TITLE = TITLE
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Montserrat:wght@500;600;700;800;900&display=swap">'
body = open(os.path.join(HERE, "page_body.html"), encoding="utf8").read()
ver = str(int(max(os.path.getmtime(os.path.join(SITE, f)) for f in ["app.js", "app.css", "catalog.js", "config.js"] + [os.path.join("brand", "reps", x) for x in os.listdir(os.path.join(SITE, "brand", "reps"))])))   # a new rep picture is a new build too

full = f"""<!DOCTYPE html>
<html lang="en">
<head>
<script>if(location.protocol==="http:")location.replace("https://"+location.host+location.pathname+location.search+location.hash);</script>
<script>document.documentElement.classList.add("js")</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{OG_TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE_URL}">
<link rel="canonical" href="{SITE_URL}">
<script type="application/ld+json" id="seo-ld">{rep_pages.home_jsonld()}</script>
<meta property="og:image" content="{SITE_URL}brand/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="brand/icon-192.png">
<link rel="apple-touch-icon" href="brand/icon-180.png">
<link rel="manifest" href="manifest.webmanifest">
<meta name="apple-mobile-web-app-title" content="DBW WISCO">
<meta name="theme-color" content="#071433">
{FONTS}
<link rel="stylesheet" href="app.css?v={ver}">
</head>
<body>
{body}
<script>window.WISCO_VER="{ver}";</script>
<script src="config.js?v={ver}"></script>
<script src="catalog.js?v={ver}"></script>
<script src="app.js?v={ver}"></script>
</body>
</html>
"""
open(os.path.join(SITE, "index.html"), "w", encoding="utf8").write(full)
open(os.path.join(SITE, "version.txt"), "w", encoding="utf8").write(ver + "\n")   # lets an open phone notice a newer build
print("wrote index.html")
print("rep pages:", ", ".join(rep_pages.build(SITE_URL, full)))
import seo_build
seo_build.apply()

if "--preview" in sys.argv:
    out = sys.argv[sys.argv.index("--preview") + 1]
    css = open(os.path.join(SITE, "app.css"), encoding="utf8").read()
    js = open(os.path.join(SITE, "app.js"), encoding="utf8").read()
    page = f"""<title>{TITLE}</title>
<meta name="claude:viewport-fit-sides" content="cover">
{FONTS}
<style>
{css}
</style>
{body}
<script src="config.js"></script>
<script src="catalog.js"></script>
<script>
{js}
</script>
"""
    open(out, "w", encoding="utf8").write(page)
    print("wrote preview", out)
