"""Reusable HTML components and the document shell."""
import html
import json

import hashlib
import os

from .data import (SITE, SERVICES, CITIES, NEARBY, BRANDS, CITY_COORDS,
                   SERVICE_AREA_POLYGON)
from .icons import icon, logo_mark
from .images import img, widths_for


def esc(s):
    return html.escape(str(s), quote=True)


_STATIC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static")


def asset(path):
    """Return an asset URL with a content hash appended.

    /css/styles.css and /js/main.js are served with max-age=604800 under fixed
    names, so without this a returning visitor keeps a week-old stylesheet after
    a deploy. That is not just cosmetic: an SVG element whose fill only exists in
    the new CSS falls back to the SVG default of solid black.
    """
    local = os.path.join(_STATIC, path.lstrip("/"))
    try:
        with open(local, "rb") as fh:
            digest = hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return path
    return f"{path}?v={digest}"


def stars(n=5):
    return '<span class="stars" aria-label="' + str(n) + ' out of 5 stars">' + ("★" * n) + "</span>"


# ----------------------------------------------------------------- doc shell
GOOGLE_FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&'
    'family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">'
)


def _all_cities():
    from .extra_pages import ALL_CITY_NAMES
    return ALL_CITY_NAMES


def base_schema():
    return {
        "@context": "https://schema.org",
        # HomeAndConstructionBusiness, not HVACBusiness: schema.org has no
        # appliance-repair type, and HVAC means heating and air conditioning.
        "@type": "HomeAndConstructionBusiness",
        "@id": SITE["url"] + "/#business",
        "name": SITE["name"],
        "image": SITE["url"] + "/images/fortex-og-portrait-1200.jpg",  # owner 2026-11-23: no other brand's appliance as the business image
        "url": SITE["url"],
        "telephone": SITE["phone"],
        "priceRange": "$$",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Huntington Beach",
            "addressRegion": "CA",
            "addressCountry": "US",
        },
        "areaServed": [{"@type": "City", "name": n} for n in _all_cities()],
        # No aggregateRating on purpose. Google's structured-data policy treats a
        # rating a business publishes about itself as self-serving and excludes
        # it for LocalBusiness, and ours is sourced from Yelp and Google rather
        # than collected on this site. It bought nothing — Google stopped showing
        # self-serving LocalBusiness stars years ago — and risked a manual
        # action. The real ratings still appear as visible, linked text.
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
             "opens": "09:00", "closes": "18:00"},
            {"@type": "OpeningHoursSpecification",
             "dayOfWeek": "Saturday", "opens": "09:00", "closes": "18:00"},
        ],
        "sameAs": [u for u in [SITE["yelp_url"], SITE.get("google_maps_url"), SITE.get("bbb_url")]
                   if u and u != "#"],
    }


# Display names for URL parts that are not services or cities (brands etc.).
BREADCRUMB_NAMES = {}


def breadcrumb_schema(path):
    """BreadcrumbList matching the visible breadcrumb, built from the URL path."""
    from .data import SERVICES_BY_SLUG, CITIES_BY_SLUG
    sections = {"services": "Services", "areas": "Service Areas"}
    parts = [x for x in path.strip("/").split("/") if x]
    if not parts or path.endswith(".html"):
        return None
    items, url = [("Home", SITE["url"] + "/")], SITE["url"]
    for i, part in enumerate(parts):
        url += "/" + part
        if i == 0:
            name = sections.get(part, part.replace("-", " ").title())
        elif parts[0] == "services" and part in SERVICES_BY_SLUG:
            name = SERVICES_BY_SLUG[part]["name"]
        elif parts[0] == "areas" and part in CITIES_BY_SLUG:
            name = CITIES_BY_SLUG[part]["name"]
        else:
            name = BREADCRUMB_NAMES.get(part, part.replace("-", " ").title())
        items.append((name, url + "/"))
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": n, "name": name, "item": u}
            for n, (name, u) in enumerate(items, 1)
        ],
    }


def page(title, desc, path, body, extra_schema=None, og_image="fortex-og-portrait",
         book_href="/book/",
         noindex=False):
    canonical = SITE["url"] + path
    # No appliance photo on the page: the Fortex portrait preview, never
    # another brand's appliance (owner 2026-11-23).
    og_image = og_image or "fortex-og-portrait"
    og_w = min(1200, widths_for(og_image)[-1])
    og = f'{SITE["url"]}/images/{og_image}-{og_w}.jpg'
    schema = [base_schema()]
    crumbs = None if noindex else breadcrumb_schema(path)
    if crumbs:
        schema.append(crumbs)
    if extra_schema:
        schema += extra_schema if isinstance(extra_schema, list) else [extra_schema]
    schema_tag = "".join(
        f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in schema
    )
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ""
    # Google Search Console ownership tag. Empty until the token is pasted into
    # data.py; verification then needs only a rebuild, no DNS change.
    gsc = SITE.get("google_site_verification", "")
    gsc_tag = f'<meta name="google-site-verification" content="{esc(gsc)}">' if gsc else ""
    # One Google tag for Ads and Analytics. Google asks for it right after
    # <head>, once per page; extra IDs are extra config lines, not extra tags.
    gids = [i for i in (SITE.get("google_analytics_id", ""), SITE.get("google_ads_id", "")) if i]
    ads_tag = (
        f'<script async src="https://www.googletagmanager.com/gtag/js?id={esc(gids[0])}"></script>\n'
        "<script>window.dataLayer=window.dataLayer||[];"
        "function gtag(){dataLayer.push(arguments);}"
        "gtag('js',new Date());"
        + "".join(f"gtag('config','{esc(i)}');" for i in gids)
        + "</script>\n"
    ) if gids else ""
    # ChatGPT Ads pixel, OpenAI's setup snippet verbatim apart from the ID.
    oai = SITE.get("openai_pixel_id", "")
    if oai:
        dbg = "true" if SITE.get("openai_pixel_debug") else "false"
        ads_tag += (
            "<script>!function(w,d,s,u){if(w.oaiq)return;var q=function(){q.q.push(arguments)};"
            "q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;"
            "var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f)}"
            '(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");'
            f'oaiq("init",{{pixelId:"{esc(oai)}",debug:{dbg}}});</script>\n'
        )
    # Click-to-call conversions for every ad platform, from one listener.
    # Google's snippet cancels the click and dials only after its callback;
    # sending alongside the click lets the dialer open immediately.
    call_to = SITE.get("google_ads_call_send_to", "")
    oai_call = SITE.get("openai_call_event", "")
    calls = []
    if gids and call_to:
        calls.append(
            f"gtag('event','conversion',{{send_to:'{esc(call_to)}',value:1.0,currency:'USD',transport_type:'beacon'}});"
        )
    ga = SITE.get("google_analytics_id", "")
    if ga:
        # GA4 only (send_to), so Ads never sees a second copy of the call.
        calls.append(
            f"gtag('event','click_to_call',{{send_to:'{esc(ga)}',transport_type:'beacon'}});"
        )
    if oai and oai_call:
        calls.append(
            f"if(window.oaiq)oaiq('measure','custom',{{type:'custom'}},{{custom_event_name:'{esc(oai_call)}'}});"
        )
    if calls:
        ads_tag += (
            "<script>document.addEventListener('click',function(e){"
            "var a=e.target.closest&&e.target.closest('a[href^=\"tel:\"]');if(!a)return;"
            + "".join(calls)
            + "},true);</script>\n"
        )
    cr = SITE.get("callrail_swap_src", "")
    callrail = f'<script type="text/javascript" src="{esc(cr)}"></script>\n' if cr else ""
    # The visible number never changes: data-calltrk-noswap on <body> keeps
    # CallRail off every text node and link, and main.js puts the session's
    # pool number into the tel: links only (CallTrk.getSwapNumbers).
    noswap = " data-calltrk-noswap" if cr else ""
    return f"""<!doctype html>
<html lang="en">
<head>
{ads_tag}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#E11B22">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og}">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta name="twitter:card" content="summary_large_image">
{robots}{gsc_tag}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/img/favicon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
{GOOGLE_FONTS}
<link rel="stylesheet" href="{asset("/css/styles.css")}">
{schema_tag}
</head>
<body data-sms="{esc(SITE['sms_href'])}"{noswap}>
{promobar()}
{header(path, book_href)}
{mobile_nav(book_href)}
<main id="main">
{body}
</main>
{footer(book_href)}
{mobilebar(book_href)}
<script src="{asset("/js/main.js")}" defer></script>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script>
<script defer src="/_vercel/insights/script.js"></script>
{callrail}</body>
</html>"""


# ----------------------------------------------------------------- brand/logo
def brand(href="/", light=False):
    return (
        f'<a class="brand" href="{href}" aria-label="{esc(SITE["name"])} home">'
        f'{logo_mark()}'
        f'<span class="word"><b>FORTEX</b><span>Appliance Repair</span></span></a>'
    )


# ----------------------------------------------------------------- promobar
def promobar():
    return (
        '<div class="promobar">'
        f'{icon("shield-plain", size=15)}<span><b>Licensed &amp; Insured</b> · CA Lic #{SITE["license"]}</span>'
        '<span class="dot">•</span>'
        f'<a href="{SITE["phone_href"]}">Call {esc(SITE["phone"])}</a>'
        '</div>'
    )


# ----------------------------------------------------------------- header/nav
def _services_menu():
    items = "".join(
        f'<a href="/services/{s["slug"]}/">{esc(s["short"])}</a>' for s in SERVICES
    )
    return (
        '<div class="menu" style="min-width:460px;display:grid;'
        'grid-template-columns:1fr 1fr;gap:2px">'
        f'{items}</div>'
    )


BRAND_MENU = [("High-end", [("sub-zero", "Sub-Zero"), ("wolf", "Wolf"), ("viking", "Viking"), ("thermador", "Thermador"),
                             ("fisher-paykel", "Fisher & Paykel"), ("monogram", "Monogram"), ("hoshizaki", "Hoshizaki")]),
              ("Everyday", [("lg", "LG"), ("samsung", "Samsung"), ("ge", "GE"), ("whirlpool", "Whirlpool"), ("kitchenaid", "KitchenAid"), ("bosch", "Bosch")])]


def _brands_menu():
    cols = "".join(
        f'<div><p class="menu-head">{esc(h)}</p>' + "".join(f'<a href="/brands/{s}/">{esc(n)}</a>' for s, n in items) + "</div>"
        for h, items in BRAND_MENU)
    return (f'<div class="menu" style="min-width:340px;display:grid;grid-template-columns:1fr 1fr;gap:2px">{cols}'
            '<a href="/brands/" style="grid-column:1/-1"><strong>All brands →</strong></a></div>')


def _areas_menu():
    items = "".join(f'<a href="/areas/{c["slug"]}/">{esc(c["name"])}</a>' for c in CITIES)
    items += '<a href="/areas/"><strong>All areas →</strong></a>'
    return f'<div class="menu">{items}</div>'


def _cur(path, target):
    if target == "/":
        return ' aria-current="page"' if path == "/" else ""
    return ' aria-current="page"' if path.startswith(target) else ""


def header(path="/", book_href="/book/"):
    book_label = "Request Appointment" if book_href != "/book/" else "Book Online"
    return f"""<header class="site-header">
<div class="wrap nav">
{brand()}
<nav class="nav-links" aria-label="Primary">
  <a href="/"{_cur(path,'/')}>Home</a>
  <span class="has-menu"><a href="/services/"{_cur(path,'/services')}>Services ▾</a>{_services_menu()}</span>
  <span class="has-menu"><a href="/brands/"{_cur(path,'/brands')}>Brands ▾</a>{_brands_menu()}</span>
  <a href="/our-work/"{_cur(path,'/our-work')}>Our Work</a>
  <a href="/areas/"{_cur(path,'/areas')}>Areas</a>
  <a href="/about/"{_cur(path,'/about')}>About</a>
  <a href="/reviews/"{_cur(path,'/reviews')}>Reviews</a>
</nav>
<div class="nav-cta">
  <a class="nav-phone" href="{SITE['phone_href']}">{icon('phone', size=18)}{esc(SITE['phone'])}</a>
  <a class="btn btn--primary" href="{book_href}">{book_label}</a>
</div>
<button class="nav-toggle" aria-label="Open menu" aria-expanded="false" data-nav-open>{icon('menu', size=26)}</button>
</div>
</header>"""


def mobile_nav(book_href="/book/"):
    book_label = "Request Appointment" if book_href != "/book/" else "Book Online"
    links = "".join(
        f'<a href="{href}">{label}</a>'
        for href, label in [
            ("/", "Home"), ("/services/", "Services"), ("/brands/", "Brands (high-end)"), ("/our-work/", "Our Work"), ("/areas/", "Service Areas"),
            ("/how-it-works/", "How It Works"), ("/about/", "About"), ("/reviews/", "Reviews"),
        ]
    )
    return f"""<div class="scrim" data-nav-close></div>
<aside class="mobile-nav" aria-label="Mobile menu">
  <div class="m-head">{brand()}<button class="nav-toggle" aria-label="Close menu" data-nav-close>{icon('close', size=26)}</button></div>
  {links}
  <a class="btn btn--primary btn--block" href="{book_href}" style="margin-top:14px">{book_label}</a>
  <a class="btn btn--outline btn--block" href="{SITE['phone_href']}" style="margin-top:10px">{icon('phone', size=18)} {esc(SITE['phone'])}</a>
</aside>"""


def mobilebar(book_href="/book/"):
    book_label = "Request Appointment" if book_href != "/book/" else "Book Online"
    return f"""<div class="mobilebar">
  <a class="call" href="{SITE['phone_href']}">{icon('phone', size=19)} Call Now</a>
  <a class="book" href="{book_href}">{icon('calendar', size=19)} {book_label}</a>
</div>"""


# ----------------------------------------------------------------- footer
def footer(book_href="/book/"):
    book_label = "Request Appointment" if book_href != "/book/" else "Book a Repair"
    svc = "".join(
        f'<li><a href="/services/{s["slug"]}/">{esc(s["short"])}</a></li>' for s in SERVICES[:8]
    )
    areas = "".join(
        f'<li><a href="/areas/">{esc(n)}</a></li>'
        for n in ["Irvine", "Newport Beach", "Huntington Beach", "Costa Mesa", "Santa Ana", "Mission Viejo"]
    )
    return f"""<footer class="site-footer">
<div class="wrap">
  <div class="footer-grid">
    <div>
      {brand(light=True)}
      <p class="footer-about">Licensed, insured, same-day appliance repair across Orange County. Honest pricing and warrantied work on every major brand.</p>
      <div class="footer-badges">
        <a href="{SITE['yelp_url']}" aria-label="Fortex on Yelp">{img('yelp-badge', sizes='64px')}</a>
      </div>
    </div>
    <div class="footer-col">
      <h4>Services</h4>
      <ul>{svc}<li><a href="/services/"><strong>All services →</strong></a></li></ul>
    </div>
    <div class="footer-col">
      <h4>Service Areas</h4>
      <ul>{areas}<li><a href="/areas/"><strong>All areas →</strong></a></li></ul>
    </div>
    <div class="footer-col">
      <h4>Contact</h4>
      <ul class="footer-contact">
        <li>{icon('phone', size=18)}<a href="{SITE['phone_href']}">{esc(SITE['phone'])}</a></li>
        <li>{icon('mail', size=18)}<a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a></li>
        <li>{icon('pin', size=18)}<span>Serving {esc(SITE['region'])}</span></li>
        <li>{icon('clock', size=18)}<span>{esc(SITE['hours'])}</span></li>
        <li>{icon('arrow-right', size=18)}<a href="/how-it-works/">How it works</a></li>
        <li>{icon('arrow-right', size=18)}<a href="/brands/">High-end brands</a></li>
      </ul>
      <a class="btn btn--primary" href="{book_href}" style="margin-top:6px">{book_label}</a>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© {{year}} {esc(SITE['name'])} · CA License #{SITE['license']} · <a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a></span>
    <div class="pay-badges" aria-label="Accepted payment methods">
      <span class="pay">VISA</span><span class="pay">Mastercard</span><span class="pay">Amex</span><span class="pay">Discover</span>
    </div>
  </div>
</div>
</footer>"""


# ----------------------------------------------------------------- sections
def trust_strip(show_count=True):
    # The home hero already shows the repair count; repeating it right below
    # wastes the strip, so the home page swaps in the pricing promise instead.
    # The two rating items link out to the actual profiles — a rating a visitor
    # can go and check beats one they have to take our word for.
    items = [
        (stars() + f" <span>{SITE['yelp_rating']} on Yelp</span>", None, SITE["yelp_url"]),
        (stars() + f" <span>{SITE['google_rating']} on Google</span>", None, SITE.get("google_url")),
        ("2,000+ repairs completed", "wrench", None) if show_count
        else ("Full price before any work starts", "dollar", None),
        (f"Licensed &amp; insured · #{SITE['license']}", "shield-plain", None),
        ("Same-day service available", "bolt", None),
        ("1-year OEM parts warranty", "award", None),
    ]
    out = []
    for label, ic, href in items:
        lead = icon(ic, size=22) if ic else ""
        if href:
            out.append(f'<a class="trust-item trust-item--link" href="{href}" '
                       f'target="_blank" rel="noopener nofollow">{lead}<span>{label}</span></a>')
        else:
            out.append(f'<div class="trust-item">{lead}<span>{label}</span></div>')
    return f'<section class="trust-strip"><div class="wrap">{"".join(out)}</div></section>'


def cta_band(heading="Ready to get your appliance fixed?", book_href="/book/",
             sub="Call now or book online and a licensed Fortex technician will be at your door, often the same day."):
    return f"""<section class="section"><div class="wrap">
  <div class="cta-band reveal">
    <h2>{esc(heading)}</h2>
    <p>{esc(sub)}</p>
    <div class="hero-cta">
      <a class="btn btn--primary btn--lg" href="{book_href}">{icon('calendar', size=20)} {"Request Appointment" if book_href != "/book/" else "Book Online"}</a>
      <a class="btn btn--ghost btn--lg" href="{SITE['phone_href']}">{icon('phone', size=20)} {esc(SITE['phone'])}</a>
    </div>
  </div>
</div></section>"""


def brand_strip():
    spans = "".join(f"<span>{esc(b)}</span>" for b in BRANDS)
    spans += '<span class="more-brands">&amp; many more</span>'
    return f"""<section class="section section--tight section--surface"><div class="wrap center">
  <p class="eyebrow">We repair all major brands</p>
  <h2 style="margin-bottom:8px">From everyday to high-end &amp; built-in</h2>
  <p class="lede center" style="margin-bottom:26px">Hands-on experience with every major appliance brand sold in the U.S.</p>
  <div class="brandstrip">{spans}</div>
</div></section>"""


# Bump this string whenever the consent wording below changes. It is submitted
# with every form, so a stored lead always records which version the customer
# actually saw — RingCentral asks for this if consent is ever challenged.
SMS_CONSENT_VERSION = "2026-08-02"

SMS_CONSENT_TEXT = (
    "By checking this box, I consent to receive conversational and customer-care SMS messages from Fortex Appliance Repair LLC regarding my service request, pricing, scheduling, appointment confirmations, repair updates, parts updates, and return visits. Messaging frequency may vary. Message and data rates may apply. Reply STOP to opt out or HELP for support. Consent is not a condition of purchase. View our "
)


def heard_about(prefix):
    """"How did you hear about us?", attribution for web leads at zero cost.

    Fortex quotes a different service-call fee depending on where the customer
    found them ($60 via Yelp, $80 via Google), and until now nothing on the site
    recorded which it was. Optional on purpose: a required field here would cost
    more bookings than the answer is worth.
    """
    opts = ["Google search", "Google Maps", "Yelp", "Friend or neighbor",
            "Saw our van", "Returning customer", "Other"]
    o = "".join(f"<option>{esc(x)}</option>" for x in opts)
    return f"""<div class="field"><label for="{prefix}heard">How did you hear about us?</label>
  <select id="{prefix}heard" name="heard_about">
    <option value="" selected>Prefer not to say</option>{o}</select></div>"""


def sms_consent(prefix, source_page):
    """Optional, unchecked-by-default SMS consent checkbox (A2P 10DLC / RingCentral).

    Must never be `required` and must never carry `checked`, the form has to
    submit fine without it, and a pre-ticked box is not valid consent.
    """
    cid = f"{prefix}sms-consent"
    return f"""<div class="consent">
  <input type="checkbox" id="{cid}" name="sms_consent" value="yes">
  <label for="{cid}">{esc(SMS_CONSENT_TEXT)}<a href="/privacy/">Privacy Policy</a> and <a href="/terms/">Terms &amp; Conditions</a>.</label>
</div>
<input type="hidden" name="sms_consent_version" value="{esc(SMS_CONSENT_VERSION)}">
<input type="hidden" name="consent_source" value="{esc(source_page)}">"""


# --- coverage map -----------------------------------------------------------
def coverage_map():
    """Real slippy map with the service area shaded, built on Leaflet.

    Tiles come straight from OpenStreetMap, no API key and no account. CARTO's
    basemap was used until it began requiring a key and stamping "API KEY
    REQUIRED" across every tile. Apple's MapKit needs a paid Apple Developer
    membership, and screenshotting Apple or Google Maps onto a commercial site
    breaks their terms, so neither of those is an option here.

    The map only initialises once it scrolls near the viewport, so the library
    and tiles cost nothing on pages the visitor never scrolls to the bottom of.
    """
    main = [
        {"name": c["name"], "lat": CITY_COORDS[c["name"]][0],
         "lon": CITY_COORDS[c["name"]][1], "url": "/book/"}
        for c in CITIES if c["name"] in CITY_COORDS
    ]
    near = [
        {"name": n, "lat": CITY_COORDS[n][0], "lon": CITY_COORDS[n][1]}
        for n in NEARBY if n in CITY_COORDS
    ]
    payload = json.dumps({
        "main": main, "near": near,
        "area": [[la, lo] for la, lo in SERVICE_AREA_POLYGON],
    }, separators=(",", ":"))

    # Plain-text fallback for no-JS and for crawlers.
    names = ", ".join([c["name"] for c in CITIES] + list(NEARBY))
    return f"""<div class="map-wrap reveal">
  <div id="fx-map" class="fx-map" data-map='{esc(payload)}'
       role="img" aria-label="Map of the Orange County area served by Fortex Appliance Repair">
    <noscript><p class="map-fallback">We serve {esc(names)}.</p></noscript>
  </div>
  <p class="map-legend">
    <span><i class="dot dot--main"></i>Our busiest cities</span>
    <span><i class="dot dot--near"></i>Also serving nearby</span>
  </p>
</div>"""


def source_url(source):
    """Profile URL for a review's source, so customers can verify it themselves."""
    return {"Yelp": SITE["yelp_url"], "Google": SITE.get("google_url")}.get(source) or ""


def review_card(r):
    name = (r.get("name") or "").strip()
    src, url = esc(r["source"]), source_url(r["source"])
    # Link the source back to the profile — a review the reader can go and
    # check is worth more than one they have to take on faith.
    src_link = (f'<a href="{url}" target="_blank" rel="noopener nofollow" '
                f'class="src">{src}</a>') if url else f'<span class="src">{src}</span>'
    if name:
        initials = "".join(p[0] for p in name.split()[:2]).upper()
        when = f' · {esc(r["date"])}' if r.get("date") else ""
        who = (f'<span class="av">{initials}</span>'
               f'<span><b>{esc(name)}</b><span>{esc(r["city"])} · '
               f'{src_link}{when}</span></span>')
    else:
        who = (f'<span class="av av--verified">{icon("check", size=20)}</span>'
               f'<span><b>Verified {src_link} review</b>'
               f'<span>{esc(r["city"])}</span></span>')
    return f"""<article class="review reveal">
  {stars(r['rating'])}
  <p>“{esc(r['text'])}”</p>
  <div class="who">{who}</div>
</article>"""


def faq_block(faqs):
    items = "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs
    )
    return f'<div class="faq">{items}</div>'


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }


def areas_grid():
    """Clean area cards (no photos) with descriptions."""
    cards = ""
    for c in CITIES:
        desc = c.get("card", "Appliance repair across " + c["name"])
        cards += f"""<a class="area-card reveal" href="/areas/{c['slug']}/">
  <div class="area-ic">{icon("pin", size=20)}</div>
  <h3>{esc(c["name"])}</h3>
  <p>{esc(desc)}</p>
</a>"""
    return f'<div class="area-cards">{cards}</div>'
