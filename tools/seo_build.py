#!/usr/bin/env python3
"""Apply the approved SEO pages after assemble.py writes the store and rep pages.

Safe to rerun. Other reps' pages are left alone. Rebuild with:
    python3 tools/assemble.py
"""
import html, json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
SRC = os.path.join(HERE, "seo")
SITE_URL = "https://dbwwisco.com/"
PAGES = [
    "concrete-blades",
    "asphalt-blades",
    "masonry-blades",
    "cutting-blades",
    "concrete-saws",
    "asphalt-saws",
    "core-bits",
]


def read(path):
    with open(path, encoding="utf8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        f.write(text)


def replace_one(pattern, value, text):
    text, n = re.subn(pattern, lambda _m: value, text, count=1, flags=re.S)
    assert n == 1, pattern
    return text


def css_href(page_path):
    # frankgreco uses <base href="../">, so a root-relative file name works on both pages.
    return "seo-content.css"


def apply_store_page(key, relpath):
    meta = json.loads(read(os.path.join(SRC, "metadata.json")))[key]
    path = os.path.join(SITE, relpath)
    text = read(path)
    title = html.escape(meta["title"], quote=True)
    desc = html.escape(meta["description"], quote=True)
    h1 = html.escape(meta["h1"])
    text = replace_one(r"<title>.*?</title>", "<title>" + title + "</title>", text)
    for attr, name, value in (
        ("name", "description", desc),
        ("property", "og:title", title),
        ("property", "og:description", desc),
    ):
        pat = r'<meta ' + attr + '="' + re.escape(name) + r'" content="[^"]*">'
        text = replace_one(pat, '<meta ' + attr + '="' + name + '" content="' + value + '">', text)
    schema = json.loads(read(os.path.join(SRC, key + ".json")))
    encoded = json.dumps(schema, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    text = replace_one(
        r'<script type="application/ld\+json" id="seo-ld">.*?</script>',
        '<script type="application/ld+json" id="seo-ld">' + encoded + "</script>",
        text,
    )
    # Keep a short crawl heading for visitors without JavaScript. The long article
    # lives after </main> so app.js can replace #app without removing it.
    text = replace_one(
        r"(?<=<!--crawl-->).*?(?=<!--/crawl-->)",
        '\n<article class="about-fallback" id="about"><h1>' + h1 + "</h1></article>\n",
        text,
    )
    fragment = read(os.path.join(SRC, key + "-content.html")).rstrip() + "\n"
    text = re.sub(r"<!--seo-content-->.*?<!--/seo-content-->\n?", "", text, flags=re.S)
    assert text.count("</main>") == 1, relpath
    text = text.replace("</main>", "</main>\n<!--seo-content-->\n" + fragment + "<!--/seo-content-->\n", 1)
    href = css_href(relpath)
    if 'href="' + href + '"' not in text:
        text = text.replace("</head>", '<link rel="stylesheet" href="' + href + '">\n</head>', 1)
    write(path, text)


def write_landing_pages():
    for key in PAGES:
        dest = os.path.join(SITE, key)
        os.makedirs(dest, exist_ok=True)
        shutil.copyfile(os.path.join(SRC, "pages", key, "index.html"), os.path.join(dest, "index.html"))


def write_sitemap():
    path = os.path.join(SITE, "sitemap.xml")
    sm = read(path)
    for key in PAGES:
        url = SITE_URL + key + "/"
        if "<loc>" + url + "</loc>" not in sm:
            sm = sm.replace("</urlset>", "  <url><loc>" + url + "</loc></url>\n</urlset>")
    write(path, sm)


def apply():
    shutil.copyfile(os.path.join(SRC, "seo-content.css"), os.path.join(SITE, "seo-content.css"))
    apply_store_page("home", "index.html")
    apply_store_page("frankgreco", os.path.join("frankgreco", "index.html"))
    write_landing_pages()
    write_sitemap()
    robots = read(os.path.join(SITE, "robots.txt"))
    assert "Allow: /" in robots and "Sitemap: https://dbwwisco.com/sitemap.xml" in robots
    print("seo pages:", ", ".join(PAGES))


if __name__ == "__main__":
    apply()
