#!/usr/bin/env python3
"""Builds the RelicShift site (static HTML, no server code).

  python3 -I live-src/build_live.py            -> ../site/     (deployed to relicshift.com on Firebase Hosting)
  python3 -I live-src/build_live.py --preview  -> ../preview/  (same site with relative links, for a private preview)

Before this: bundle stage.js with three.js into assets/stage.js, and run tools/relief.py (see README.md).
"""
import glob, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pages_data import PAGES                       # noqa: E402  text of the four WooCommerce search pages
from products_data import PRODUCTS, PACK, EXTRA, FILM, G  # noqa: E402
from previews import preview                       # noqa: E402

BASE = "https://relicshift.com"
SUPPORT = "support@relicshift.com"
VER = "20270101a"
TODAY = "2027-01-01"
# Visit counting is off unless the build is given a Cloudflare Web Analytics site token: --analytics=TOKEN
ANALYTICS = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--analytics=")), "")
MODE, DEPTH = "live", 0
SEARCH = ('<meta name="claude:search" content="Preview of the RelicShift company website: an editorial deep navy site for '
          'WooCommerce GST plugins and Edge extensions. The home page is a scroll-driven 3D film with one glass device per product, a frosted layer that clears where you touch; '
          'each product leads with a moving preview of its interface and a Try for free button.">')
SEARCH_PAGES = {p["slug"]: p for p in PAGES}
BY_ID = {p["id"]: p for p in PRODUCTS}


def esc(s):
    return html.escape(s, quote=True)


def U(p):
    """Site path -> link. Root-relative on the live site, relative files in the preview."""
    if MODE == "live":
        return p
    path, _, frag = p.partition("#")
    path, _, query = path.partition("?")
    if not path:
        return "#" + frag
    if path.endswith("/"):
        path += "index.html"
    return "../" * DEPTH + path.lstrip("/") + ("?" + query if query else "") + ("#" + frag if frag else "")


CSS = open(os.path.join(HERE, "site.css"), encoding="utf-8").read().replace("RELIC1", "assets/relic-1.jpg").replace("RELIC2", "assets/relic-2.jpg")
JS = open(os.path.join(HERE, "site.js"), encoding="utf-8").read()
MARK = ('<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect x="2.5" y="2.5" width="22" height="22" rx="3" fill="none" stroke="currentColor" stroke-width="2"/>'
        '<rect x="9.5" y="9.5" width="22" height="22" rx="3" fill="#7A8EFF"/></svg>')
ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34"><rect width="34" height="34" rx="7" fill="#0B1026"/><rect x="4.5" y="4.5" width="18" height="18" rx="3" fill="none" stroke="#F3F4F8" stroke-width="2"/>'
           '<rect x="11.5" y="11.5" width="18" height="18" rx="3" fill="#7A8EFF"/></svg>\n')


def ld(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in objs)


def beacon():
    if not ANALYTICS or MODE != "live":
        return ""
    return ("<script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" "
            f"data-cf-beacon='{json.dumps({'token': ANALYTICS})}'></script>\n")


def head(title, desc, path, extra="", inner=True, here=""):
    url = BASE + path
    right = (f'<a class="to-products" aria-label="All products" href="{U("/products/")}"{" aria-current=\"page\"" if here == "products" else ""}><span>All products</span> {ARROW}</a>')
    return f"""<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>{SEARCH if MODE == "preview" else ""}<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#0B1026"><meta name="color-scheme" content="dark">
<link rel="icon" href="{U('/favicon.svg')}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{U('/style.css?v=' + VER)}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:site_name" content="RelicShift"><meta name="twitter:card" content="summary">
{extra}{beacon()}</head><body{' class="inner"' if inner else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="chrome{' solid' if inner else ''}"><div class="wrap">
<a class="brand" href="{U('/')}" aria-label="RelicShift home">{MARK}<span>RelicShift</span></a>
{right}
</div></header>
<main id="main">
"""


def foot():
    prods = "".join(f'<li><a href="{U(p["path"])}">{esc(p["name"])}</a></li>' for p in PRODUCTS) + f'<li><a href="{U(PACK["path"])}">GST Pro Pack</a></li>'
    return f"""</main>
<footer class="site-foot"><div class="wrap">
<div class="lead-col"><span class="mark">{MARK}RelicShift</span>
<p class="big">Experience the shift.</p>
<p style="margin:22px 0 0;max-width:460px;color:var(--nt2)">RelicShift builds focused software for online businesses and for the developers who run them.</p></div>
<div class="col"><h2>Products</h2><ul>{prods}</ul></div>
<div class="col"><h2>Company</h2><ul><li><a href="{U('/products/')}">All products</a></li><li><a href="{U('/guides/')}">GST guides</a></li><li><a href="{U('/privacy/')}">Privacy</a></li><li><a href="mailto:{SUPPORT}">{SUPPORT}</a></li></ul>
<p style="margin:16px 0 0;font-size:14px;color:var(--nt3)">Payments and licence keys are handled by Gumroad.</p></div>
</div><div class="wrap legal">© 2027 RelicShift</div></footer>
<script src="{U('/site.js?v=' + VER)}" defer></script>
</body></html>
"""


def finished(html_str):
    """Previews are written in their finished state; site.js plays them from the start where motion is welcome."""
    html_str = re.sub(r'class="([^"]*)"((?:\s+[\w-]+="[^"]*")*?)\s+data-s="', lambda m: f'class="{m[1]} on"{m[2]} data-s="', html_str)
    return re.sub(r'class="([^"]*)"((?:\s+[\w-]+="[^"]*")*?)\s+data-k="', lambda m: f'class="{m[1]} k"{m[2]} data-k="', html_str)


def actions(p, primary="Try for free", learn=True):
    # "Try for free" only where a free version can be installed today; otherwise the button opens the plans.
    if p.get("free", {}).get("url"):
        out = f'<a class="btn" href="{U(p["path"] + "#free")}">{primary} {ARROW}</a>'
    else:
        out = f'<a class="btn" href="{U(p["path"] + "#pricing")}">See plans {ARROW}</a>'
    if learn:
        out += f'<a class="text-link" href="{U(p["path"])}">Learn more</a>'
    return out


def home():
    global DEPTH
    DEPTH = 0
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "RelicShift", "url": BASE + "/", "email": SUPPORT, "logo": BASE + "/favicon.svg"}
    desc = "RelicShift builds focused software for online businesses: WooCommerce plugins for GST returns, e-way bills and e-invoices in India, and privacy-first extensions for Microsoft Edge."
    names = ["Start"] + [p["name"] for p in PRODUCTS] + ["GST Pro Pack"]
    rail = "".join(f'<button type="button" data-ch="{i}" aria-label="Go to {esc(t)}"><i></i><span>{esc(t)}</span></button>' for i, t in enumerate(names))
    chs = [f"""<div class="ch ch0" data-ch="0"><div class="t"><p class="kicker">RelicShift</p>
<h1 class="h-xl">Experience the shift.</h1>
<p class="lead">Business software has worked the same way for twenty years. We build focused tools that take the busywork out of running an online business, starting with online shops in India and the developers who build for the web.</p>
<div class="cta"><a class="btn" href="{U('/products/')}">Explore our products {ARROW}</a></div></div></div>"""]
    for i, p in enumerate(PRODUCTS):
        title, specs = FILM[p["id"]]
        dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in specs)
        chs.append(f"""<div class="ch" data-ch="{i + 1}" id="{p['id']}"><div class="t"><p class="kicker"><span class="num">0{i + 1}</span>{esc(p['group'])} · {esc(p['name'])}</p>
<h2 class="h-l">{esc(title)}</h2><p class="lead">{esc(p['line'])}</p><dl class="specs">{dl}</dl>
<div class="cta">{actions(p)}</div></div><div class="still">{preview(p['id'])}</div></div>""")
    chs.append(f"""<div class="ch" data-ch="7" id="pack"><div class="t"><p class="kicker"><span class="num">07</span>For WooCommerce · GST Pro Pack</p>
<h2 class="h-l">Three tools. One key.</h2><p class="lead">{esc(PACK['line'])}</p>
<div class="cta"><a class="btn" href="{U(PACK['path'])}">Discover the pack {ARROW}</a></div></div><div class="still">{preview('pack')}</div></div>""")
    principles = [("Your data stays where it lives.", "Our WooCommerce plugins make files on your own server. Orders are never sent to us, and there is no API account to hand over."),
                  ("Upgrade when the work grows.", "Our Edge extensions are free on Microsoft Edge Add-ons. Pro adds the bulk work, with a licence key and a full refund within 14 days."),
                  ("Nothing watches you.", "Our browser extensions carry no analytics, no ads and no remote code. The only network call is the Pro licence check.")]
    out = [head("RelicShift: software for online businesses", desc, "/", ld(org), inner=False)]
    out.append(f"""<section class="story" id="story" aria-label="RelicShift and its products" data-stage="{U('/assets/stage.js?v=' + VER)}" data-relic="{U('/assets/relic-1.jpg')}">
<div class="snaps" aria-hidden="true">{''.join('<span class="snap"></span>' for _ in range(8))}</div>
<div class="story-pin">
<canvas class="frost" aria-hidden="true"></canvas>
<canvas class="gl" aria-hidden="true"></canvas>
<div class="scrim" aria-hidden="true"></div>
<div class="chs wrap">{''.join(chs)}</div>
<nav class="rail" aria-label="Products">{rail}</nav>
<p class="corner bl" aria-hidden="true">Software for online business<br><b>RelicShift</b></p>
<p class="corner br" aria-hidden="true">Move or touch<br><b>to wipe the glass</b></p>
<p class="hint" aria-hidden="true"><i></i>Scroll</p>
</div>
</section>
<section class="wrap statement" aria-label="Our idea">
<p><span>The old web was heavy, manual, built to last for ever.</span> It's gone, and good riddance. <em>What comes next</em> should feel light.</p>
</section>
<section class="principles"><div class="wrap"><p class="eyebrow">How we build</p><h2 class="h-l" style="max-width:820px">Software you can trust with your business.</h2>
<ol>{''.join(f'<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for a, b in principles)}</ol>
<div class="cta" style="margin-top:50px"><a class="btn" href="{U('/products/')}">Explore our products {ARROW}</a></div></div></section>
""")
    out.append(foot())
    return finished("".join(out))


def products():
    global DEPTH
    DEPTH = 1
    index, frames = [], []
    groups = [("For WooCommerce", [p for p in PRODUCTS if p["kind"] == "woo"]), ("For Microsoft Edge", [p for p in PRODUCTS if p["kind"] == "ext"])]
    k = 0
    for gname, items in groups:
        index.append(f'<li class="grp">{gname}</li>')
        for p in items:
            index.append(f'<li><a href="#{p["id"]}">{esc(p["name"])}</a></li>')
            frames.append(f"""<section class="frame{' flip' if k % 2 else ''}" id="{p['id']}" aria-labelledby="h-{p['id']}">
<div class="vis"><div class="stagepanel{['', ' t2', ' t3'][k % 3]}">{preview(p['id'])}</div></div>
<div class="txt"><p class="kicker">{esc(p['group'])}</p><h2 id="h-{p['id']}">{esc(p['name'])}</h2><p class="d">{esc(p['line'])}</p>
<p class="then"><b>Until now</b> {esc(p['then'])}</p><div class="cta">{actions(p)}</div></div></section>""")
            k += 1
    index.append('<li class="grp">Bundles</li>' + f'<li><a href="#pack">GST Pro Pack</a></li>')
    frames.append(f"""<section class="frame{' flip' if k % 2 else ''}" id="pack" aria-labelledby="h-pack">
<div class="vis"><div class="stagepanel">{preview('pack')}</div></div>
<div class="txt"><p class="kicker">Bundle for WooCommerce</p><h2 id="h-pack">GST Pro Pack</h2><p class="d">{esc(PACK['line'])}</p>
<div class="cta"><a class="btn" href="{U(PACK['path'])}">Discover the pack {ARROW}</a></div></div></section>""")
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": "RelicShift products",
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"], "url": BASE + p["path"]} for i, p in enumerate(PRODUCTS + [PACK])]}
    desc = "RelicShift products: GSTR-1 Ready, E-Invoice Ready, EWB Ready and CODGate for WooCommerce, HeaderGlass and Tabsure for Microsoft Edge, and the GST Pro Pack."
    out = [head("Products | RelicShift", desc, "/products/", ld(itemlist), here="products")]
    out.append(f"""<section class="wrap page-head"><p class="eyebrow">Our products</p>
<h1 class="h-xl">Focused tools for the work that slows a business down.</h1>
<p class="lead">Focused tools for WooCommerce shops in India and for Microsoft Edge. Start with what you need, and move to Pro when the work grows.</p>
<p class="cap">Product screens are shown in simplified form.</p></section>
<div class="wrap catalog"><ol class="index" aria-label="Products">{''.join(index)}</ol><div class="frames">{''.join(frames)}</div></div>
""")
    out.append(foot())
    return finished("".join(out))


def tiers(p, plans, free):
    out = []
    if free is not None:
        if free["url"]:
            fbtn = f'<a class="ghost" href="{esc(free["url"])}" target="_blank" rel="noopener">Try for free</a>'
        else:
            fbtn = f'<span class="ghost" aria-disabled="true" style="color:var(--mut)!important;cursor:default">Coming soon on {esc(free["where"])}</span>'
        out.append(f'<div class="tier" id="free"><h3>Free</h3><p class="price">$0</p><p>{esc(free["status"])}</p>{fbtn}</div>')
    for i, (name, scope, price, per, slug) in enumerate(plans):
        cls = "tier main" if i == 0 else "tier"
        b = "btn" if i == 0 else "ghost"
        out.append(f'<div class="{cls}"><h3>{esc(name)}</h3><p class="price">{esc(price)}<small>{esc(per)}</small></p><p>{esc(scope)}</p>'
                   f'<a class="{b}" href="{G}{slug}" target="_blank" rel="noopener">Choose {esc(name)}</a></div>')
    return '<div class="tiers">' + "".join(out) + "</div>"


def detail(p, content, is_pack=False):
    """content: dict with title, description, h1, lead, sections, faq, (category), related."""
    global DEPTH
    DEPTH = 1
    path = p["path"]
    url = BASE + path
    plans = p["plans"]
    offers = [{"@type": "Offer", "name": f"{p['name']} {name}", "price": price.lstrip("$"), "priceCurrency": "USD", "url": G + slug,
               "availability": "https://schema.org/InStock"} for name, _, price, _, slug in plans]
    app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": p["name"], "url": url, "description": content["description"],
           "applicationCategory": content.get("category", "BusinessApplication"),
           "operatingSystem": "Microsoft Edge" if p.get("kind") == "ext" else "WordPress with WooCommerce",
           "publisher": {"@type": "Organization", "name": "RelicShift", "url": BASE + "/"}, "offers": offers}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in content["faq"]]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "RelicShift", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Products", "item": BASE + "/products/"},
        {"@type": "ListItem", "position": 3, "name": p["name"], "item": url}]}
    pid = "pack" if is_pack else p["id"]
    has_free = (not is_pack) and bool(p["free"]["url"])
    hero_actions = (f'<a class="btn" href="#free">Try for free {ARROW}</a><a class="text-link" href="#pricing">See plans</a>' if has_free else
                    f'<a class="btn" href="#pricing">See plans {ARROW}</a>')
    out = [head(content["title"], content["description"], path, ld(app, faq, crumbs), here="")]
    out.append(f"""<section class="wrap p-hero"><div class="txt">
<p class="crumb"><a href="{U('/')}">RelicShift</a> › <a href="{U('/products/')}">Products</a> › {esc(p['name'])}</p>
<p class="kicker">{esc(p.get('group', 'Bundle for WooCommerce'))}</p>
<h1>{esc(content['h1'])}</h1><p class="lead">{esc(content['lead'])}</p>
<div class="cta">{hero_actions}</div></div>
<div class="vis"><div class="stagepanel">{preview(pid)}</div><p class="cap">Shown in simplified form.</p></div></section>
<article class="doc"><div class="doc-paper">
{content['sections'].strip()}
<h2>Questions</h2>
{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in content['faq'])}
</div></article>
<section class="pricing" id="pricing" aria-labelledby="h-pricing"><p class="eyebrow">Plans</p>
<h2 class="h-l" id="h-pricing">{'Choose your pack' if is_pack else ('Start free. Upgrade when the work grows.' if has_free else 'Choose your plan')}</h2>
{tiers(p, plans, p['free'] if has_free else None)}
<p class="fine">Prices are in US dollars; in India, Gumroad shows the price in rupees at checkout. Gumroad handles payment and tax and emails your licence key. Full refund if you reply to your receipt within 14 days.</p>
""")
    if p.get("kind") == "ext" and not p["free"]["url"]:
        out.append(f'<p class="soon">{esc(p["free"]["status"])} Pro unlocks the extension once it is listed.</p>')
    if not is_pack and p.get("kind") == "woo" and p["id"] in ("gstr1", "einvoice", "ewb"):
        out.append(f'<p class="fine">Need GSTR-1, e-invoices and e-way bills together? The <a href="{U(PACK["path"])}">GST Pro Pack</a> unlocks all three Pro plugins with one key.</p>')
    out.append("</section>\n")
    guide = next((g for g in GUIDES if GUIDE_FOR.get(g["slug"]) == p["id"]), None)
    if guide:
        out.append(f'<section class="wrap" style="max-width:1040px;padding-top:70px"><p class="eyebrow">Guide</p><div class="rel">'
                   f'<a href="{U(guide["path"])}"><b>{esc(guide["title"])}</b>{esc(guide["meta_description"])}</a></div></section>\n')
    rel = content.get("related") or []
    if rel:
        out.append('<section class="wrap" style="max-width:1040px;padding-top:70px"><p class="eyebrow">Also from RelicShift</p><div class="rel">' + "".join(
            f'<a href="{U(r["path"])}"><b>{esc(r["name"])}</b>{esc(r["line"])}</a>' for r in rel) + "</div></section>\n")
    out.append(foot())
    return finished("".join(out))


def notfound():
    global DEPTH
    DEPTH = 0
    return (head("Page not found | RelicShift", "This page does not exist.", "/404.html") +
            f'<section class="wrap page-head" style="padding-bottom:80px"><p class="eyebrow">Page not found</p><h1 class="h-xl">This page has moved, or never existed.</h1>'
            f'<div class="cta"><a class="btn" href="{U("/")}">Go to the home page {ARROW}</a><a class="text-link" href="{U("/products/")}">All products</a></div></section>' + foot())


# ---- GST guides (Markdown in src/guides/, copied from the marketing articles) ----
GUIDES = []
GUIDE_FOR = {"gstr1-tables-for-woocommerce-orders": "gstr1", "e-way-bill-courier-parcels-online-store": "ewb", "do-i-need-e-invoicing": "einvoice"}


def load_guides():
    import markdown
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "guides", "*.md"))):
        raw = open(f, encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n", raw, re.S)
        meta = {k.strip(): v.strip().strip('"') for k, v in (l.split(":", 1) for l in m[1].splitlines() if ":" in l)}
        body = raw[m.end():]
        body = re.sub(r"^# .*\n", "", body.lstrip(), count=1)
        body = re.sub(r"(?<![(<\"])(https?://[^\s)<>]+[^\s)<>.,;:])", r"<\1>", body)   # bare source addresses become links
        h = markdown.markdown(body, extensions=["tables"])
        h = h.replace('href="https://relicshift.com/', 'href="/')
        h = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', h)
        out.append(dict(meta, html=h, path=f"/guides/{meta['slug']}/"))
    return sorted(out, key=lambda g: g["date"], reverse=True)


def localize(h):
    return re.sub(r'href="(/[^"]*)"', lambda m: f'href="{U(m[1])}"', h)


def guide_page(g):
    global DEPTH
    DEPTH = 2
    url = BASE + g["path"]
    art = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["meta_description"],
           "datePublished": g["date"], "dateModified": g["date"], "mainEntityOfPage": url,
           "author": {"@type": "Organization", "name": "RelicShift", "url": BASE + "/"},
           "publisher": {"@type": "Organization", "name": "RelicShift", "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/favicon.svg"}}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "RelicShift", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "GST guides", "item": BASE + "/guides/"},
        {"@type": "ListItem", "position": 3, "name": g["title"], "item": url}]}
    prod = BY_ID.get(GUIDE_FOR.get(g["slug"], ""))
    rel = (f'<section class="wrap" style="max-width:1040px;padding-top:70px"><p class="eyebrow">The product for this</p><div class="rel">'
           f'<a href="{U(prod["path"])}"><b>{esc(prod["name"])}</b>{esc(prod["line"])}</a></div></section>\n') if prod else ""
    when = __import__("datetime").date.fromisoformat(g["date"]).strftime("%-d %B %Y")
    return (head(f'{g["title"]} | RelicShift', g["meta_description"], g["path"], ld(art, crumbs)) +
            f'<section class="wrap page-head"><p class="crumb"><a href="{U("/")}">RelicShift</a> › <a href="{U("/guides/")}">GST guides</a></p>'
            f'<h1 class="h-xl">{esc(g["title"])}</h1><p class="lead" style="max-width:760px">Published {when}</p></section>\n'
            f'<article class="doc guide"><div class="doc-paper">\n{localize(g["html"])}\n</div></article>\n' + rel + foot())


def guides_index(gs):
    global DEPTH
    DEPTH = 1
    items = "".join(f'<a href="{U(g["path"])}"><b>{esc(g["title"])}</b>{esc(g["meta_description"])}</a>' for g in gs)
    return (head("GST guides for WooCommerce sellers in India | RelicShift",
                 "Plain guides to GSTR-1, e-way bills and e-invoicing for online shops in India, written from the official GST sources.", "/guides/") +
            f'<section class="wrap page-head"><p class="eyebrow">GST guides</p><h1 class="h-xl">GST, explained for online shops.</h1>'
            f'<p class="lead" style="max-width:760px">Plain answers to the GST questions online sellers in India ask most, written from the official sources and checked against the current rules.</p></section>\n'
            f'<section class="wrap" style="max-width:1040px;padding-top:40px;padding-bottom:40px"><div class="rel guides-list">{items}</div></section>\n' + foot())


def site_privacy():
    global DEPTH
    DEPTH = 1
    counting = ("<h2>Visit counts</h2><p>We count visits with Cloudflare Web Analytics, which sets no cookies and does not track you across sites. "
                "It uses no cookies or local storage and does not fingerprint visitors. We see totals only: pages read, referring sites, countries and browsers.</p>"
                if ANALYTICS else
                "<h2>Visit counts</h2><p>This website sets no cookies and runs no analytics or advertising scripts.</p>")
    body = f"""<h2>This website</h2>
<p>relicshift.com is hosted on Google Firebase Hosting, which keeps standard server logs (such as IP address, time and page requested) to deliver the site and keep it secure. Fonts load from Google Fonts.</p>
{counting}
<h2>Purchases</h2>
<p>Our paid plans are sold through Gumroad, which acts as the seller of record and handles payment, tax and billing under its own privacy policy. We receive your name, email address and order details from Gumroad only to provide your licence and support.</p>
<h2>Our products</h2>
<p>Our WooCommerce plugins create files on your own server and do not send your orders to us. Our browser extensions have their own policies: <a href="{U('/privacy/headerglass.html')}">HeaderGlass</a> and <a href="{U('/privacy/tabsure.html')}">Tabsure</a>.</p>
<h2>Contact</h2>
<p>Questions or deletion requests: <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>"""
    return (head("Privacy | RelicShift", "How relicshift.com and RelicShift's products handle information.", "/privacy/") +
            f'<section class="wrap page-head"><p class="eyebrow">Privacy</p><h1 class="h-xl">Privacy at RelicShift</h1>'
            f'<p class="lead" style="max-width:760px">Effective {"1 January 2027"}.</p></section>\n<article class="doc"><div class="doc-paper">{body}</div></article>\n' + foot())


def main():
    global MODE
    MODE = "preview" if "--preview" in sys.argv else "live"
    out_dir = os.path.join(HERE, "..", "preview" if MODE == "preview" else "site")

    def write(rel, text):
        path = os.path.join(out_dir, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    global GUIDES
    gs = GUIDES = load_guides()
    write("style.css", CSS)
    write("site.js", JS)
    write("favicon.svg", FAVICON)
    write("index.html", home())
    write("products/index.html", products())
    slug_of = {"gstr1": "gstr1-json-woocommerce", "ewb": "bulk-e-way-bill-woocommerce", "einvoice": "e-invoice-woocommerce", "codgate": "partial-cod-woocommerce"}
    for p in PRODUCTS:
        if p["id"] in slug_of:
            sp = SEARCH_PAGES[slug_of[p["id"]]]
            rel = [BY_ID[k] for k, v in slug_of.items() if v in sp["related"]]
            content = dict(title=sp["title"], description=sp["description"], h1=sp["h1"], lead=sp["lead"], sections=sp["sections"], faq=sp["faq"], category=sp["category"], related=rel)
        else:
            e = EXTRA[p["id"]]
            content = dict(e, category="DeveloperApplication" if p["id"] == "headerglass" else "UtilitiesApplication",
                           related=[BY_ID["tabsure" if p["id"] == "headerglass" else "headerglass"]])
        write(p["path"].strip("/") + "/index.html", detail(p, content))
    write(PACK["path"].strip("/") + "/index.html", detail(PACK, dict(EXTRA["pack"], related=[BY_ID["gstr1"], BY_ID["einvoice"], BY_ID["ewb"]]), is_pack=True))
    for g in gs:
        write(g["path"].strip("/") + "/index.html", guide_page(g))
    write("guides/index.html", guides_index(gs))
    write("privacy/index.html", site_privacy())
    write("404.html", notfound())
    if MODE == "live":
        write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
        urls = (["/", "/products/"] + [p["path"] for p in PRODUCTS] + [PACK["path"], "/guides/"] + [g["path"] for g in gs]
                + ["/privacy/", "/privacy/headerglass.html", "/privacy/tabsure.html"])
        write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
              + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    print("built", MODE, "into", os.path.normpath(out_dir))


if __name__ == "__main__":
    main()
