#!/usr/bin/env python3
"""Build the Fortex static site into dist/.

Renders every page, copies static assets, and writes sitemap.xml, robots.txt,
the web manifest, and Netlify config. Does NOT touch dist/images (run
scripts/optimize_images.py for those).

Usage:
  python3 scripts/optimize_images.py   # once, or when photos change
  python3 build.py                     # rebuild HTML/CSS/JS
"""
import datetime
import os
import shutil

from site_gen.pages import all_pages
from site_gen.data import SITE

if not SITE.get("form_endpoint"):
    raise SystemExit(
        "Refusing to build: SITE['form_endpoint'] is empty in site_gen/data.py.\n"
        "The booking and quote forms would post nowhere and drop every lead "
        "without showing the customer an error.\n"
        "Create a form at https://formspree.io, then set form_endpoint to its "
        "URL (e.g. https://formspree.io/f/xdkoblqz)."
    )

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
STATIC = os.path.join(ROOT, "static")
YEAR = datetime.date.today().year
TODAY = datetime.date.today().isoformat()

# Paths excluded from the sitemap (utility/thank-you/error pages)
NOINDEX = {"/book/thank-you/", "/404.html"}


def write(path, content):
    full = os.path.join(DIST, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def copy_static():
    for sub in ("css", "js", "img"):
        src = os.path.join(STATIC, sub)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(DIST, sub), dirs_exist_ok=True)
    # static/root/* lands at the site root — for files that must sit at an exact
    # top-level URL, such as the Google Search Console verification file.
    root_src = os.path.join(STATIC, "root")
    if os.path.isdir(root_src):
        shutil.copytree(root_src, DIST, dirs_exist_ok=True)


def canonical_of(path):
    # "/services/index.html" -> "/services/"
    p = "/" + path.lstrip("/")
    if p.endswith("/index.html"):
        p = p[: -len("index.html")]
    return p


def write_sitemap(paths):
    urls = []
    for p in sorted(set(paths)):
        if p in NOINDEX:
            continue
        prio = "1.0" if p == "/" else ("0.8" if (p.startswith("/services/") or p.startswith("/areas/")) else "0.6")
        urls.append(
            f"  <url><loc>{SITE['url']}{p}</loc><lastmod>{TODAY}</lastmod>"
            f"<changefreq>weekly</changefreq><priority>{prio}</priority></url>"
        )
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "\n".join(urls) + "\n</urlset>\n")
    write("/sitemap.xml", xml)


def write_meta_files():
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE['url']}/sitemap.xml\n")
    write("/site.webmanifest", (
        '{\n'
        f'  "name": "{SITE["name"]}",\n'
        '  "short_name": "Fortex",\n'
        '  "start_url": "/",\n'
        '  "display": "standalone",\n'
        '  "background_color": "#ffffff",\n'
        '  "theme_color": "#E11B22",\n'
        '  "icons": [\n'
        '    { "src": "/img/favicon.svg", "type": "image/svg+xml", "sizes": "any" },\n'
        '    { "src": "/img/favicon-192.png", "type": "image/png", "sizes": "192x192" },\n'
        '    { "src": "/img/favicon-512.png", "type": "image/png", "sizes": "512x512" },\n'
        '    { "src": "/img/apple-touch-icon.png", "type": "image/png", "sizes": "180x180" }\n'
        '  ]\n}\n'
    ))
    write("/llms.txt", llms_txt())
    # Vercel serves dist/ as-is; 404.html is picked up automatically and the
    # cache headers live in vercel.json at the repo root.


def llms_txt():
    """Plain-text site summary for AI assistants (llmstxt.org), built from data.py."""
    from site_gen.data import CITIES, NEARBY, SERVICES, BRANDS, _PRICE
    u = SITE["url"]
    lines = [
        f"# {SITE['name']}", "",
        f"> Licensed (CA #{SITE['license']}) and insured appliance repair across {SITE['region']}. "
        "Technicians come to the customer; there is no walk-in shop. "
        "Service visit is waived with any repair. "
        "1-year warranty on OEM parts, 90 days on labor. "
        "OEM parts by default; a lower-cost aftermarket part is offered when it would do the job without losing quality, and the customer decides.", "",
        f"- Phone: {SITE['phone']}",
        f"- Email: {SITE['email']}",
        f"- Hours: {SITE['hours']}, Sunday closed",
        "- Based in: Huntington Beach, CA (mobile service, no walk-in shop)",
        f"- Book online: {u}/book/", "",
        "## Pricing and warranty", "",
        f"- {_PRICE}",
        "- The $80 service call applies to every appliance repair. Wine cellar cooling "
        "systems are refrigeration work and carry a $120 service call; it is waived on "
        "approval the same way. Outside Orange County a travel fee is quoted when you call.",
        "- Dryer vent: we inspect exhaust restrictions and clean dryer vents that exit through an exterior side wall; "
        "we do not clean vents that exit through the roof.",
        f"- Warranty: {SITE['warranty'].replace(' · ', ', ')}.", "",
        "## Services", "",
    ]
    lines += [f"- [{s['name']}]({u}/services/{s['slug']}/)" for s in SERVICES]
    from site_gen.brands import BRAND_PAGES, COMBO_PAGES
    lines += ["", "## Brands serviced", "", ", ".join(BRANDS), "",
              "## Brand pages (estimated repair ranges, not fixed prices)", ""]
    lines += [f"- [{b['name']}]({u}/brands/{s}/)" for s, b in BRAND_PAGES.items()]
    lines += [f"- [{c['noun']} repair]({u}/services/{us}/{bs}/)" for (bs, us), c in COMBO_PAGES.items()]
    lines += ["", "## Service areas", ""]
    from site_gen.extra_pages import AREA_GROUPS
    lines += [f"- All of Orange County, CA: {u}/areas/"]
    lines += [f"- {g}: {n}" for g, n in AREA_GROUPS]
    lines += ["", "## Photos from real jobs", "", f"- [Our work]({u}/our-work/)", "",
              f"## Reviews (checked {SITE['ratings_checked']})", "",
              f"- Yelp: {SITE['yelp_rating']} stars, {SITE['yelp_reviews']} reviews ({SITE['yelp_url']})",
              f"- Google: {SITE['google_rating']} stars, {SITE['google_reviews']} reviews ({SITE['google_maps_url']})",
              "", "## About", "",
              f"- [How it works]({u}/how-it-works/)", f"- [About]({u}/about/)",
              f"- [Reviews]({u}/reviews/)", ""]
    return "\n".join(lines)


def make_apple_icon():
    """Rasterize the favicon via sips: apple-touch-icon, PNG sizes and /favicon.ico.

    Safari ignores SVG favicons and Google Search asks for a raster icon of at
    least 48px, so the SVG alone leaves the tab blank there.
    """
    import subprocess
    svg = os.path.join(STATIC, "img", "favicon.svg")
    img = os.path.join(DIST, "img")
    quiet = dict(check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for name, px in [("apple-touch-icon.png", 180), ("favicon-48.png", 48),
                         ("favicon-192.png", 192), ("favicon-512.png", 512)]:
            subprocess.run(["sips", "-s", "format", "png", "-z", str(px), str(px), svg,
                            "--out", os.path.join(img, name)], **quiet)
        subprocess.run(["sips", "-s", "format", "ico", os.path.join(img, "favicon-48.png"),
                        "--out", os.path.join(DIST, "favicon.ico")], **quiet)
        return os.path.exists(os.path.join(DIST, "favicon.ico"))
    except Exception:
        return False


def clean_dist():
    """Remove generated output but keep dist/images (expensive to rebuild)."""
    if not os.path.isdir(DIST):
        return
    for entry in os.listdir(DIST):
        if entry == "images":
            continue
        path = os.path.join(DIST, entry)
        shutil.rmtree(path) if os.path.isdir(path) else os.remove(path)


def main():
    os.makedirs(DIST, exist_ok=True)
    clean_dist()
    pages = all_pages()
    paths = []
    for path, html in pages:
        html = html.replace("{year}", str(YEAR))
        write(path, html)
        paths.append(canonical_of(path))
    copy_static()
    write_sitemap(paths)
    write_meta_files()
    icon_ok = make_apple_icon()

    n_imgs = len(os.listdir(os.path.join(DIST, "images"))) if os.path.isdir(os.path.join(DIST, "images")) else 0
    print(f"Built {len(pages)} pages -> dist/")
    for p in sorted(canonical_of(x[0]) for x in pages):
        print(f"  {p}")
    print(f"Static copied. apple-touch-icon: {'ok' if icon_ok else 'skipped'}. "
          f"dist/images variants: {n_imgs}")
    print("Run a local preview with:  cd dist && python3 -m http.server 8080")


if __name__ == "__main__":
    main()
