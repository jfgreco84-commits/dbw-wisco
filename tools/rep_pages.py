"""Give every rep their own address and their own link thumbnail.

  <phone-name>/index.html   a tiny page that forwards to the store with that rep attached
  brand/share/<phone-name>.jpg   the picture a phone shows when the link is texted

Reads the roster from config.js. Run by assemble.py; safe to run by hand.
"""
import os, re, html, json
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = ROOT   # the site is the repository root
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
RESERVED = {"brand", "img", "share", "team", "tools"}


def roster():
    src = open(os.path.join(SITE, "config.js"), encoding="utf8").read()
    block = src[src.index("reps: ["):]
    out = []
    for m in re.finditer(r'\{\s*name:\s*"([^"]+)",[^{}]*?photo:\s*"([^"]*)".*?aka:\s*\[([^\]]*)\]', block):
        aka = re.findall(r'"([^"]+)"', m.group(3))
        em = re.search(r'email:\s*"([^"]*)"', m.group(0)); ce = re.search(r'cell:\s*"([^"]*)"', m.group(0))
        so = re.search(r'solo:\s*true', m.group(0))
        ti = re.search(r'title:\s*"([^"]*)"', m.group(0)); na = re.search(r'national:\s*true', m.group(0))
        if aka and aka[0] not in RESERVED: out.append(dict(solo=bool(so), title=ti.group(1) if ti else "", national=bool(na), name=m.group(1), photo=m.group(2), slug=aka[0], also=[x for x in aka[1:] if x not in RESERVED], email=em.group(1) if em else "", cell=ce.group(1) if ce else ""))
    return out


def font(size):
    try: return ImageFont.truetype(BOLD, size)
    except OSError: return ImageFont.load_default()


def share_image(rep, dest):
    base = Image.open(os.path.join(SITE, "brand", "share.jpg")).convert("RGB")
    if rep.get("national"):   # the United States logo in place of the Wisconsin one
        strip = base.crop((704, 0, 712, 430)).resize((496, 430), Image.BILINEAR); base.paste(strip, (704, 0))
        usa = Image.open(os.path.join(SITE, "brand", "logo-usa.webp")).convert("RGBA"); uw = 400; usa = usa.resize((uw, int(usa.height * uw / usa.width)), Image.LANCZOS)
        base.paste(usa, (950 - uw // 2, 215 - usa.height // 2), usa)
    d = ImageDraw.Draw(base)
    d.rectangle([0, 40, 700, 600], fill=(9, 22, 58))
    y = 70
    pic = os.path.join(SITE, "brand", "reps", rep["photo"]) if rep["photo"] else ""
    if pic and os.path.exists(pic):
        av = Image.open(pic).convert("RGB").resize((230, 230), Image.LANCZOS)
        mask = Image.new("L", (230, 230), 0); ImageDraw.Draw(mask).ellipse([0, 0, 229, 229], fill=255)
        d.ellipse([56, y - 4, 56 + 237, y + 233], fill=(255, 255, 255))
        base.paste(av, (60, y), mask)
    else:
        ini = "".join(w[0] for w in rep["name"].split()[:2]).upper()
        d.ellipse([56, y - 4, 56 + 237, y + 233], fill=(255, 255, 255)); d.ellipse([60, y, 289, y + 229], fill=(29, 78, 216))
        d.text((175, y + 115), ini, fill="white", font=font(96), anchor="mm")
    name = rep["name"].replace("“", '"').replace("”", '"')
    size = 62
    while size > 30 and d.textlength(name, font=font(size)) > 600: size -= 2
    d.text((60, 330), name, fill="white", font=font(size))
    title = (rep.get("title") or "YOUR BLADE GUY").upper()
    lines = title.split(" AND ", 1) if len(title) > 30 and " AND " in title else [title]
    ty = 410
    for ln in lines:
        ts = 40 if not rep.get("title") else 36
        while ts > 20 and d.textlength(ln, font=font(ts)) > 610: ts -= 1
        d.text((60, ty), ln, fill=(255, 196, 37), font=font(ts)); ty += ts + 10
    if len(lines) == 1: ty = 480
    else: ty += 8
    d.text((60, ty), "Reorder diamond blades in 60 seconds.", fill=(214, 224, 255), font=font(25 if len(lines) > 1 else 27))
    d.text((60, ty + (42 if len(lines) > 1 else 50)), "Diamond Blade Warehouse" if rep.get("national") else "DBW WISCO", fill=(255, 255, 255), font=font(25 if len(lines) > 1 else 27))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    base.save(dest, quality=84)


def short_name(name):
    """What shows under the icon on a phone's home screen: first and last name, no nickname in quotes."""
    n = re.sub(r'[“"].*?[”"]\s*', "", name).strip()
    return "Big Frank" if n.startswith("Big Frank") else n


def home_icons(rep):
    """Square icons for 'Add to Home Screen', made from the rep's picture."""
    d = os.path.join(SITE, "brand", "repicon"); os.makedirs(d, exist_ok=True)
    pic = os.path.join(SITE, "brand", "reps", rep["photo"]) if rep["photo"] else ""
    for size in (180, 512):
        if pic and os.path.exists(pic):
            im = Image.open(pic).convert("RGB").resize((size, size), Image.LANCZOS)
        else:
            im = Image.new("RGB", (size, size), (9, 22, 58)); dr = ImageDraw.Draw(im)
            dr.text((size // 2, size // 2), "".join(w[0] for w in rep["name"].split()[:2]).upper(), fill="white", font=font(size // 2), anchor="mm")
        im.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(os.path.join(d, "%s-%d.png" % (rep["slug"], size)), optimize=True)


PRODUCTS = "Superblade G3, T-Rex, Dragon and Dragon Supreme"


def grab_setting(key):
    src = open(os.path.join(SITE, "config.js"), encoding="utf8").read()
    m = re.search(r'\b%s:\s*"([^"]*)"' % re.escape(key), src)
    return m.group(1) if m else ""


def phone_bits(cell):
    d = re.sub(r"\D", "", cell or "")
    if len(d) == 11 and d.startswith("1"):
        d = d[1:]
    if len(d) != 10:
        return "", "", ""
    return ("(%s) %s-%s" % (d[:3], d[3:6], d[6:]), "+1" + d, "+1-%s-%s-%s" % (d[:3], d[3:6], d[6:]))


def manager():
    pretty, tel, schema = phone_bits(grab_setting("textNumber"))
    return dict(name=grab_setting("managerName") or "Frank Greco",
                title=grab_setting("managerTitle") or "General Sales Manager of the Wisconsin division",
                email=grab_setting("orderEmail"), pretty=grab_setting("textDisplay") or pretty,
                tel=tel, schema=schema)


def org_node():
    m = manager()
    return {
        "@type": ["LocalBusiness", "Organization"],
        "@id": "https://dbwwisco.com/#business",
        "name": "DBW WISCO",
        "url": "https://dbwwisco.com/",
        "logo": "https://dbwwisco.com/brand/logo.webp",
        "image": "https://dbwwisco.com/brand/share.jpg",
        "description": "DBW WISCO is the Wisconsin division of Diamond Blade Warehouse. Diamond blades, concrete saw blades, core bits and diamond chain, shipped same day or next.",
        "telephone": m["schema"],
        "email": m["email"],
        "parentOrganization": {"@type": "Organization", "name": "Diamond Blade Warehouse, LLC", "foundingDate": "1987"},
        "areaServed": [{"@type": "State", "name": "Wisconsin"}, {"@type": "City", "name": "Milwaukee"}],
        "employee": {"@id": "https://dbwwisco.com/frankgreco/#frank"},
        "knowsAbout": ["diamond blades", "concrete saw blades", "Superblade G3", "T-Rex", "Dragon", "Dragon Supreme"],
    }


def frank_person():
    m = manager()
    return {
        "@type": "Person",
        "@id": "https://dbwwisco.com/frankgreco/#frank",
        "name": m["name"],
        "jobTitle": m["title"],
        "telephone": m["schema"],
        "email": m["email"],
        "url": "https://dbwwisco.com/frankgreco/",
        "image": "https://dbwwisco.com/brand/reps/frank.webp",
        "worksFor": {"@id": "https://dbwwisco.com/#business"},
    }


def home_jsonld():
    graph = [org_node(), frank_person(), {
        "@type": "WebSite", "@id": "https://dbwwisco.com/#website",
        "url": "https://dbwwisco.com/", "name": "DBW WISCO",
        "publisher": {"@id": "https://dbwwisco.com/#business"},
    }]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


def rep_title_text(r):
    if "frank" in r["slug"]:
        return "Frank Greco, diamond blades in Milwaukee and Wisconsin | DBW WISCO"
    if r.get("title"):
        return "%s, %s, Diamond Blade Warehouse" % (r["name"], r["title"])
    return "%s, your blade guy at DBW WISCO" % r["name"]


def rep_description(r):
    if "frank" in r["slug"]:
        m = manager()
        return "Frank Greco sells diamond blades and concrete saw blades in Milwaukee and Wisconsin for DBW WISCO. Call %s or email %s." % (m["pretty"], m["email"])
    pretty, _tel, _schema = phone_bits(r.get("cell"))
    email = r.get("email") or ""
    tail = (" Call %s or email %s." % (pretty, email)) if pretty and email else ((" Call %s." % pretty) if pretty else "")
    if r.get("national"):
        return "%s, %s at Diamond Blade Warehouse. Diamond blades and concrete saw blades, shipped nationwide.%s" % (r["name"], r.get("title") or "Diamond Blade Warehouse", tail)
    return "%s is your blade guy at DBW WISCO in Wisconsin. Diamond blades and concrete saw blades, plus core bits and chain.%s" % (r["name"], tail)


def rep_jsonld(r, site_url):
    url = "%s%s/" % (site_url, r["slug"])
    if "frank" in r["slug"]:
        data = json.loads(home_jsonld())
        data["@graph"].append({
            "@type": "WebPage", "@id": url + "#webpage", "url": url, "name": rep_title_text(r),
            "isPartOf": {"@id": "https://dbwwisco.com/#website"},
            "mainEntity": {"@id": "https://dbwwisco.com/frankgreco/#frank"},
        })
        return json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    pretty, _tel, schema = phone_bits(r.get("cell"))
    if r.get("national"):
        works = {"@type": "Organization", "name": "Diamond Blade Warehouse, LLC", "url": "https://www.diamondbladewarehouse.com/"}
        about = None
    else:
        works = {"@id": "https://dbwwisco.com/#business"}
        about = {"@id": "https://dbwwisco.com/#business"}
    person = {"@type": "Person", "@id": url + "#person", "name": r["name"], "jobTitle": r.get("title") or "Sales", "url": url, "worksFor": works}
    if schema:
        person["telephone"] = schema
    if r.get("email"):
        person["email"] = r["email"]
    if r.get("photo"):
        person["image"] = site_url + "brand/reps/" + r["photo"]
    page = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": rep_title_text(r), "mainEntity": {"@id": url + "#person"}}
    if about:
        page["about"] = about
    graph = [person, page] if r.get("national") else [org_node(), person, page]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


def crawl_links():
    return """<ul>
    <li><a href="#reorder">Reorder diamond blades</a></li>
    <li><a href="#finder">Find a concrete saw blade</a></li>
    <li><a href="#shop">Shop blades, core bits and chain</a></li>
    <li><a href="#saw-deal">Saw packages</a></li>
  </ul>"""


def rep_crawl(r):
    if "frank" in r["slug"]:
        m = manager()
        inner = """<article class="about-fallback" id="about">
  <h1>Diamond blades. Right now.</h1>
  <h2>Frank Greco, diamond blades in Milwaukee and Wisconsin</h2>
  <p>Frank Greco is General Sales Manager of DBW WISCO, the Wisconsin division of Diamond Blade Warehouse. This page is his. Text, call or email him and the note comes straight to Frank.</p>
  <p>He covers diamond blades and concrete saw blades for Milwaukee and the rest of Wisconsin, and ships the rest of the country same day or next. Core bits and diamond chain too.</p>
  <p>The blades contractors ask him for by name are %s. Tell him the material, the saw and the size.</p>
  <p>Text or call <a href="tel:%s">%s</a> or email <a href="mailto:%s">%s</a>.</p>
  %s
</article>""" % (PRODUCTS, html.escape(m["tel"]), html.escape(m["pretty"]), html.escape(m["email"]), html.escape(m["email"]), crawl_links())
    elif r.get("national"):
        name, title = html.escape(r["name"]), html.escape(r.get("title") or "")
        pretty, tel, _schema = phone_bits(r.get("cell"))
        email = r.get("email") or ""
        contact = '<p>Text or call <a href="tel:%s">%s</a> or email <a href="mailto:%s">%s</a>.</p>' % (html.escape(tel), html.escape(pretty), html.escape(email), html.escape(email))
        inner = """<article class="about-fallback" id="about">
  <h1>Diamond blades. Right now.</h1>
  <h2>%s, %s</h2>
  <p>%s is %s at Diamond Blade Warehouse. Order diamond blades, concrete saw blades, core bits and diamond chain. Shipped same day or next.</p>
  <p>Lines include %s.</p>
  %s
  %s
</article>""" % (name, title, name, title, PRODUCTS, contact, crawl_links())
    else:
        name = html.escape(r["name"])
        who = html.escape(short_name(r["name"]).split(" ")[0])
        pretty, tel, _schema = phone_bits(r.get("cell"))
        email = r.get("email") or ""
        contact = '<p>Text or call <a href="tel:%s">%s</a> or email <a href="mailto:%s">%s</a>.</p>' % (html.escape(tel), html.escape(pretty), html.escape(email), html.escape(email)) if pretty and email else ""
        inner = """<article class="about-fallback" id="about">
  <h1>Diamond blades. Right now.</h1>
  <h2>%s at DBW WISCO</h2>
  <p>%s takes diamond blade and concrete saw blade orders for DBW WISCO, the Wisconsin division of Diamond Blade Warehouse. Core bits and diamond chain too.</p>
  <p>Lines include %s. Tell %s the material, the saw and the size.</p>
  %s
  %s
</article>""" % (name, name, PRODUCTS, who, contact, crawl_links())
    return "<!--crawl-->\n" + inner + "<!--/crawl-->"


def write_sitemap(site_url, slugs):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in [site_url] + ["%s%s/" % (site_url, s) for s in slugs]:
        lines.append("  <url><loc>%s</loc></url>" % u)
    lines.append("</urlset>")
    open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf8").write("\n".join(lines) + "\n")


def build(site_url, full=None):
    """full = the finished index.html. Each rep gets a real copy of the store at /<phone-name>/ with their own
    title, thumbnail, home-screen icon and name, so it can be saved to a phone and always opens as theirs."""
    made = []
    for r in roster():
        slug = r["slug"]
        share_image(r, os.path.join(SITE, "brand", "share", slug + ".jpg")); home_icons(r)
        tagline = (", %s, Diamond Blade Warehouse" % r["title"]) if r.get("title") else ", your blade guy at DBW WISCO"
        name = html.escape(r["name"], quote=True); tagline = html.escape(tagline, quote=True); short = html.escape(short_name(r["name"]), quote=True)
        title_html = html.escape(rep_title_text(r), quote=True)
        desc_html = html.escape(rep_description(r), quote=True)
        d = os.path.join(SITE, slug); os.makedirs(d, exist_ok=True)
        json.dump({"name": short_name(r["name"]) + (" · Diamond Blade Warehouse" if r.get("national") else " · DBW WISCO"), "short_name": short_name(r["name"]), "start_url": "./", "scope": "./", "display": "standalone",
                   "background_color": "#071433", "theme_color": "#071433",
                   "icons": [{"src": "../brand/repicon/%s-%d.png" % (slug, z), "sizes": "%dx%d" % (z, z), "type": "image/png"} for z in (180, 512)]},
                  open(os.path.join(d, "manifest.webmanifest"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
        page = full
        def sub(pattern, repl):
            nonlocal page
            page, n = re.subn(pattern, lambda m: repl, page, count=1); assert n == 1, pattern
        sub(r"<head>", '<head>\n<base href="../">')
        # Before the script runs (or where it never does), the page already names the rep, not the owner.
        digits = re.sub(r"\D", "", r.get("cell", ""))[-10:]
        if r.get("email") and len(digits) == 10 and "frank" not in slug:
            pretty = "(%s) %s-%s" % (digits[:3], digits[3:6], digits[6:]); first = html.escape(short_name(r["name"]).split(" ")[0], quote=True)
            page = page.replace("text (414) 213-0084 or email fgreco@diamondbladewarehouse.com", "text %s or email %s" % (pretty, html.escape(r["email"])))
            for a, b in (("Text Frank", "Text " + first), ("Call Frank", "Call " + first), ("Email Frank", "Email " + first), ("Ask Frank", "Ask " + first), ("Big Frank says", first + " says"), ("Hide Big Frank", "Hide " + first)):
                page = page.replace(">" + a + "<", ">" + b + "<").replace('"' + a + '"', '"' + b + '"')
            if r.get("photo"): page = page.replace('src="brand/reps/frank.webp" alt="Frank Greco" width="64" height="64" class="repface" data-askimg', 'src="brand/reps/%s" alt="%s" width="64" height="64" class="repface" data-askimg' % (r["photo"], html.escape(r["name"], quote=True)))
        if r.get("national"):   # the United States logo and the full company name, already in place before the script runs
            page = page.replace('src="brand/logo.webp"', 'src="brand/logo-usa.webp"')
            page = page.replace('<span><b>DBW WISCO</b><small>A division of Diamond Blade Warehouse, LLC</small></span>', ('<span><b>Diamond Blade <br>Warehouse</b><small class="two">%s</small></span>' % html.escape(r["title"]).replace(" and ", "<br>", 1)) if len(r["title"]) > 30 and " and " in r["title"] else '<span><b>Diamond Blade <br>Warehouse</b><small><i class="nm">%s · </i>%s</small></span>' % (name, html.escape(r["title"])))
            page = page.replace('aria-label="DBW WISCO home"', 'aria-label="Diamond Blade Warehouse home"').replace('alt="DBW WISCO"', 'alt="Diamond Blade Warehouse"').replace('<b class="footname">DBW WISCO</b>', '<b class="footname">Diamond Blade Warehouse</b>')
            for a, b in (('<span>★ A division of Diamond Blade Warehouse, LLC</span>', '<span data-orig="★ A division of Diamond Blade Warehouse, LLC">★ In business since 1987</span>'),
                         ('<span class="footsub">A division of Diamond Blade Warehouse, LLC. In business since 1987.</span>', '<span class="footsub" data-orig="A division of Diamond Blade Warehouse, LLC. In business since 1987.">Diamond Blade Warehouse, LLC. In business since 1987.</span>')):
                assert page.count(a) == 1, a; page = page.replace(a, b)
            page = page.replace('<html lang="en">', '<html lang="en" class="natl">', 1); assert 'class="natl"' in page and "logo-usa" in page
        if r.get("solo"): page = page.replace(">Text it to Frank<", ">Text it to %s<" % html.escape(short_name(r["name"]).split(" ")[0]))
        sub(r"<title>.*?</title>", "<title>%s</title>" % title_html)
        sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc_html)
        sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % title_html)
        sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc_html)
        sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s%s/">' % (site_url, slug))
        sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s%s/">' % (site_url, slug))
        sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="%sbrand/share/%s.jpg">' % (site_url, slug))
        sub(r'<link rel="icon" href="[^"]*">', '<link rel="icon" href="brand/repicon/%s-180.png">' % slug)
        sub(r'<link rel="apple-touch-icon" href="[^"]*">', '<link rel="apple-touch-icon" href="brand/repicon/%s-180.png">' % slug)
        sub(r'<link rel="manifest" href="[^"]*">', '<link rel="manifest" href="%s/manifest.webmanifest">' % slug)
        sub(r'<meta name="apple-mobile-web-app-title" content="[^"]*">', '<meta name="apple-mobile-web-app-title" content="%s">' % short)
        sub(r'<script>window\.WISCO_VER=', '<script>window.WISCO_REP="%s";</script>\n<script>window.WISCO_VER=' % slug)
        page, n_crawl = re.subn(r"<!--crawl-->.*?<!--/crawl-->", lambda _m: rep_crawl(r), page, count=1, flags=re.S)
        assert n_crawl == 1, "crawl block missing for " + slug
        page, n_ld = re.subn(r'(<script type="application/ld\+json" id="seo-ld">).*?(</script>)', lambda m: m.group(1) + rep_jsonld(r, site_url) + m.group(2), page, count=1, flags=re.S)
        assert n_ld == 1, "json-ld missing for " + slug
        if r.get("national") or r.get("solo"):
            visible = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", "", page).replace("dbwwisco.com", "")
            bad = re.search(r"Frank|fgreco|213-0084|DBW WISCO", visible)
            assert not bad, "%s still names the Wisconsin office (%r)" % (slug, bad.group(0) if bad else "")
        open(os.path.join(d, "index.html"), "w", encoding="utf8").write(page)
        # every other name they go by forwards to their page
        for nm in r.get("also", []):
            ad = os.path.join(SITE, nm); os.makedirs(ad, exist_ok=True)
            open(os.path.join(ad, "index.html"), "w", encoding="utf8").write(
                '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
                '<meta name="robots" content="noindex, follow">'
                '<title>%s</title><meta property="og:title" content="%s">'
                '<meta property="og:image" content="%sbrand/share/%s.jpg"><meta name="twitter:card" content="summary_large_image">'
                '<link rel="canonical" href="%s%s/"><meta http-equiv="refresh" content="0; url=../%s/">'
                '<script>location.replace("../%s/" + location.search);</script></head>'
                '<body style="font:16px system-ui;background:#071433;color:#fff;padding:24px"><a style="color:#fff" href="../%s/">Open %s</a></body></html>\n'
                % (title_html, title_html, site_url, slug, site_url, slug, slug, slug, slug, name))
        made.append(slug)
    # The rep tools are not linked anywhere on the site. Reps reach them at <site>/team/.
    d = os.path.join(SITE, "team"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf8").write(
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
        '<meta name="viewport" content="width=device-width, initial-scale=1"><title>DBW WISCO rep tools</title>'
        '<meta http-equiv="refresh" content="0; url=../?tools=1"><script>location.replace("../?tools=1");</script>'
        '</head><body><a href="../?tools=1">Open the rep tools</a></body></html>\n')
    write_sitemap(site_url, made)
    return made


if __name__ == "__main__":
    import assemble  # noqa: F401  (assemble calls build())
