"""Page renderers. Each returns (path, html)."""
from urllib.parse import quote
from .components import (
    page, esc, stars, icon, img, trust_strip, cta_band, brand_strip,
    review_card, faq_block, faq_schema, areas_grid, sms_consent, coverage_map,
    heard_about,
)
from .data import (
    SITE, SERVICES, SERVICES_BY_SLUG, CITIES, NEARBY, STEPS, WHY, STATS,
    REVIEWS, HOME_FAQ, BRANDS, BOOKING_APPLIANCES, CITY_PAGES,
)


# ----------------------------------------------------------- real job photos
from . import media as _media  # noqa: E402
from .images import is_portrait, picture  # noqa: E402
from .cases import service_story_section, CASES_BY_SERVICE, dryer_problems_section  # noqa: E402
# Service heroes/galleries stay as in data.py (owner asked on 2026-11-12 to
# keep the original photos); media.HEROES / GALLERIES are not applied.
TEAM_PHOTO = _media.slug(_media.TEAM[0][0])
WORK_PHOTO = "job-tech-control-board-shoe-covers"


def photo_card(href, photo, title, desc="", more="Learn more", ic=None):
    """Card led by a real job photo; an icon panel when there is no right photo."""
    d = f"<p>{esc(desc)}</p>" if desc else ""
    top = (f"<span class=\"photo-card__img\">{img(photo, sizes='(max-width:700px) 92vw, 300px')}</span>" if photo
           else f'<span class="photo-card__img photo-card__img--icon">{icon(ic or "wrench", size=56)}</span>')
    return f"""<a class="photo-card reveal" href="{href}">
  {top}
  <span class="photo-card__body"><h3>{esc(title)}</h3>{d}
  <span class="more">{esc(more)} {icon('arrow-right', size=16)}</span></span></a>"""


# ----------------------------------------------------------- shared fragments
def steps_section(heading="What to expect", sub="From first call to a working appliance, with no surprises along the way.",
                  fee="$80"):
    # fee: the service call printed in step 4. Defaults to the $80 on appliance
    # repairs; wine cellar cooling is refrigeration work and passes $120, so
    # this block can never contradict that page's own pricing (owner, 2026-12-09).
    rows = ""
    for i, (ic, title, body) in enumerate(STEPS, 1):
        if fee != "$80":
            title = title.replace("$80", fee)
        rows += f"""<li class="steps-row">
  <span class="steps-n">{i}</span>
  <div><h3>{esc(title)}</h3><p>{esc(body)}</p></div>
</li>"""
    return f"""<section class="section section--surface"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">{esc(heading)}</p>
    <h2>From first call to fixed</h2><p class="lede">{esc(sub)}</p></div>
  <div class="steps-wrap">
    <ol class="steps-list reveal">{rows}</ol>
    <figure class="steps-photo reveal">{img(TEAM_PHOTO, sizes='(max-width:900px) 92vw, 420px')}
      <figcaption>Who you can expect at your door</figcaption></figure>
  </div>
</div></section>"""


def video_section(poster="fridge-branded"):
    vid = SITE.get("video_id", "")
    play = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'
    points = [
        ("clock", "On time, every time. We respect your schedule"),
        ("dollar", "An upfront price before any work begins"),
        ("leaf", "Tidy, booties-on service that leaves no mess"),
    ]
    plist = "".join(
        f'<li>{icon(ic, size=20)}<span>{esc(t)}</span></li>' for ic, t in points
    )
    return f"""<section class="section section--surface" id="video"><div class="wrap">
  <div class="split">
    <div>
      <p class="eyebrow">Watch · 60 seconds</p>
      <h2>See a real Fortex repair, start to finish</h2>
      <p class="lede" style="margin-top:14px">No mystery and no upsell. Watch exactly how a visit goes, the diagnosis, the fix, and the clean-up, so you know what to expect before we knock on your door.</p>
      <ul class="aside-list" style="margin-top:22px;gap:14px">{plist}</ul>
      <a class="btn btn--primary" style="margin-top:26px" href="/book/">{icon('calendar', size=18)} Book Your Repair</a>
    </div>
    <div class="video-embed reveal" data-yt="{esc(vid)}" role="button" tabindex="0" aria-label="Play video">
      <span class="video-tag"><span class="yt">YouTube</span> Our process</span>
      <button class="video-play" aria-label="Play video">{play}</button>
      {img(poster, sizes='(max-width:1000px) 92vw, 560px')}
    </div>
  </div>
</div></section>"""


def home_quote_form():
    opts = "".join(f"<option>{esc(label)}</option>" for label, _ic in BOOKING_APPLIANCES)
    bullets = [
        ("bolt", "Same-day &amp; next-day appointments"),
        ("dollar", "Free service call with your repair"),
        ("award", "1-year warranty on OEM parts, 90 days on labor"),
    ]
    blist = "".join(f'<li>{icon(ic, size=20)}<span>{t}</span></li>' for ic, t in bullets)
    return f"""<section class="section section--surface" id="quote"><div class="wrap">
  <div class="quote-grid">
    <div>
      <p class="eyebrow">Free quote</p>
      <h2>Book your repair in under a minute</h2>
      <p class="lede" style="margin-top:12px">Tell us what's wrong and we'll text or call right back to confirm your same-day or next-day appointment.</p>
      <ul class="aside-list" style="margin-top:20px;gap:13px">{blist}</ul>
    </div>
    <form class="form-card" name="quote" method="POST" action="{esc(SITE['form_endpoint'])}" data-booking>
      <input type="hidden" name="_next" value="{esc(SITE['url'])}/book/thank-you/">
      <input type="hidden" name="_subject" value="New quote request, fortexappliancerepair.com">
      <p class="hp"><label>Don't fill this out: <input name="_gotcha" tabindex="-1" autocomplete="off"></label></p>
      <div class="field-row">
        <div class="field"><label for="q-appl">Appliance <span class="req">*</span></label>
          <select id="q-appl" name="appliance" required><option value="" disabled selected>Choose…</option>{opts}</select></div>
        <div class="field"><label for="q-name">Your name <span class="req">*</span></label>
          <input id="q-name" name="name" autocomplete="name" required></div>
      </div>
      <div class="field-row">
        <div class="field"><label for="q-phone">Phone <span class="req">*</span></label>
          <input id="q-phone" name="phone" type="tel" autocomplete="tel" required></div>
        <div class="field"><label for="q-zip">ZIP code</label>
          <input id="q-zip" name="zip" inputmode="numeric" autocomplete="postal-code" placeholder="92602"></div>
      </div>
      <div class="field"><label for="q-issue">What's wrong? <span class="req">*</span></label>
        <input id="q-issue" name="issue" placeholder="e.g. Fridge not cooling and making noise" required></div>
      {heard_about('q-')}
      {sms_consent('q-', '/')}
      <input type="hidden" name="lead_source" value="Unknown" data-lead-source>
      <input type="hidden" name="contact_method" value="Website Form">
      <input type="hidden" name="landing_page" value="" data-landing-page>
      <input type="hidden" name="ad_params" value="" data-ad-params>
      <button class="btn btn--primary btn--lg btn--block" type="submit">{icon('calendar', size=20)} Get My Free Quote</button>
      <p class="form-note">No obligation. We'll never share your information.</p>
    </form>
  </div>
</div></section>"""


def why_split(photo=None, heading="Orange County trusts Fortex", show_photo=True):
    """Why Fortex: a plain list with check marks next to a photo of the team.

    The old version put a decorative icon on every point; a real photo of the
    technicians does more for trust than six stock symbols.

    Owner brief 2026-11-23: every Why Fortex block shows the same portrait of
    a Fortex technician, whatever photo the caller passes (appliance photos
    stay in heroes, stories and galleries)."""
    items = "".join(
        f"<li>{icon('check-circle', size=22)}<div><h3>{esc(t)}</h3><p>{esc(b)}</p></div></li>"
        for _ic, t, b in WHY)
    # On a page whose first screen already shows the portrait, the benefits
    # stand alone as text (owner 2026-11-23: never the same portrait twice).
    media = (f'<div class="media media--trust reveal">{picture("fortex-trust-portrait", sizes="(max-width:1000px) calc(100vw - 32px), 520px")}</div>'
             if show_photo else "")
    return f"""<section class="section"><div class="wrap">
  <div class="split{'' if show_photo else ' split--text'}">
    {media}
    <div>
      <p class="eyebrow">Why Fortex</p><h2>{esc(heading)}</h2>
      <ul class="why-list">{items}</ul>
    </div>
  </div>
</div></section>"""


SERVICE_GROUPS = [
    ("Refrigerators & freezers", "sz-builtin-sxs",
     ["refrigerator-repair", "freezer-repair"]),
    ("Wine", SERVICES_BY_SLUG["wine-cellar-cooling-repair"]["photo"],
     ["wine-cooler-repair", "wine-cellar-cooling-repair"]),
    ("Cooking", "pro-range-gold",
     ["oven-repair", "stove-cooktop-repair", "microwave-repair"]),
    ("Dishwashers & disposals", SERVICES_BY_SLUG["dishwasher-repair"]["photo"],
     ["dishwasher-repair", "garbage-disposal-repair"]),
    ("Laundry", "lg-washtower",
     ["washing-machine-repair", "dryer-repair"]),
    ("Commercial", "commercial-line",
     ["commercial-freezer-repair", "ice-machine-repair",
      ("oven-repair", "Commercial Ovens"), ("stove-cooktop-repair", "Commercial Ranges & Stoves"),
      ("dishwasher-repair", "Commercial Dishwashers")]),
]


def services_tiles(heading="What we fix", title="Repair for every major appliance",
                   sub="Pick your appliance to see common problems, what we check and what it usually costs."):
    groups = ""
    for name, photo, slugs in SERVICE_GROUPS:
        items = [x if isinstance(x, tuple) else (x, SERVICES_BY_SLUG[x]["short"]) for x in slugs]
        links = "".join(
            f'<li><a href="/services/{x}/"><span>{esc(label)}</span>'
            f'{icon("arrow-right", size=18)}</a></li>' for x, label in items)
        # No commercial pages of their own yet: do not suggest every piece of
        # commercial equipment is covered (owner package 2026-11-21, section 8).
        note = ('<p class="svc-group__note">Commercial appliance requests are reviewed before scheduling. '
                'Tell us the equipment type and brand so we can confirm whether we can help.</p>'
                if name == "Commercial" else "")
        groups += f"""<div class="svc-group reveal">
  <div class="svc-group__photo">{img(photo, sizes='(max-width:700px) 92vw, 300px')}</div>
  <h3>{esc(name)}</h3>
  <ul class="svc-group__list">{links}</ul>{note}
</div>"""
    return f"""<section class="section section--surface" id="services"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">{esc(heading)}</p>
    <h2>{esc(title)}</h2><p class="lede">{esc(sub)}</p></div>
  <div class="svc-groups">{groups}</div>
</div></section>"""


def services_grid(heading="What we fix", title="Repair for every major appliance",
                  sub="From refrigerators to ice machines, our licensed technicians repair all major brands across Orange County."):
    cards = ""
    for s in SERVICES:
        cards += f"""<a class="svc-card reveal" href="/services/{s['slug']}/">
  <div class="ic">{icon(s['icon'], size=28)}</div>
  <h3>{esc(s['short'])}</h3><p>{esc(s['card'])}</p>
  <span class="more">Learn more {icon('arrow-right', size=16)}</span>
</a>"""
    return f"""<section class="section section--surface" id="services"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">{esc(heading)}</p>
    <h2>{esc(title)}</h2><p class="lede">{esc(sub)}</p></div>
  <div class="cards grid-4">{cards}</div>
</div></section>"""


def stats_band():
    cells = "".join(f'<div class="stat"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in STATS)
    return f'<section class="section section--tight section--slate"><div class="wrap"><div class="stats">{cells}</div></div></section>'


def source_panel():
    """Shown where quotes used to be: the rating and a way to go and read it.

    Reproducing the review text would be republishing other people's writing
    from Yelp, which is the thing the roadmap decided against.
    """
    cards = [
        ("Yelp", SITE["yelp_rating"], f"{SITE['yelp_reviews']} reviews", SITE["yelp_url"], "Read them on Yelp"),
        ("Google", SITE["google_rating"], f"{SITE['google_reviews']} reviews", SITE["google_url"], "Read them on Google"),
    ]
    out = ""
    for name, rating, count, url, label in cards:
        out += f"""<a class="src-card reveal" href="{url}" target="_blank" rel="noopener nofollow">
  <span class="src-card__rating">{rating}</span>
  {stars()}
  <span class="src-card__where">on {name} · {count}</span>
  <span class="more">{label} {icon('arrow-right', size=16)}</span>
</a>"""
    return f'<div class="src-cards">{out}</div>'


def reviews_section(items=None, heading="Reviews"):
    items = items if items is not None else REVIEWS[:3]
    cards = "".join(review_card(r) for r in items) if items else source_panel()
    return f"""<section class="section section--surface" id="reviews"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">{esc(heading)}</p>
    <h2>What our customers say</h2>
    <p class="lede">Don't take our word for it. Both profiles are public, so go and read them.</p></div>
  {cards}
  <div class="rating-summary">
    <a class="rating-pill" href="{SITE['yelp_url']}" target="_blank" rel="noopener nofollow">{stars()} <b>{SITE['yelp_rating']}</b> on Yelp · {SITE['yelp_reviews']} reviews</a>
    <a class="rating-pill" href="{SITE['google_url']}" target="_blank" rel="noopener nofollow">{stars()} <b>{SITE['google_rating']}</b> on Google</a>
  </div>
  <div class="center" style="margin-top:26px"><a class="btn btn--outline" href="/reviews/">Read more reviews {icon('arrow-right', size=16)}</a></div>
</div></section>"""


def _area_chips():
    from .extra_pages import area_chips
    return area_chips()


def areas_section():
    return f"""<section class="section"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">Service area</p>
    <h2>Same-day appliance repair across Orange County</h2>
    <p class="lede">Technicians across the whole county, from Seal Beach to San Clemente.</p></div>
  {_area_chips()}
</div></section>"""


def home_faq_section(faqs=None):
    faqs = faqs or HOME_FAQ
    return f"""<section class="section section--surface"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">FAQ</p><h2>Questions, answered</h2></div>
  <div style="display:flex;justify-content:center">{faq_block(faqs)}</div>
</div></section>"""


# ----------------------------------------------------------------- home
def render_home():
    body = f"""
<section class="hero">
  <span class="hero-glow"></span>
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow"><span style="color:var(--yellow)">{icon('star', size=15)}</span> Orange County's top-rated appliance repair</p>
      <h1>Same-Day <span class="accent">Appliance Repair</span> in Orange County</h1>
      <p class="hero-sub">Serving Huntington Beach, Irvine, Anaheim and all of Orange County since 2024.</p>
      <div class="hero-cta">
        <a class="btn btn--primary btn--lg" href="/book/">{icon('calendar', size=20)} Book Online</a>
        <a class="btn btn--outline btn--lg" href="{SITE['phone_href']}">{icon('phone', size=20)} {esc(SITE['phone'])}</a>
      </div>
      <ul class="hero-points">
        <li><a href="{SITE['yelp_url']}" target="_blank" rel="noopener nofollow">{stars()}<span>{SITE['yelp_rating']} on Yelp · {SITE['yelp_reviews']} reviews</span></a></li>
        <li>{icon('check-circle', size=20)}<span>2,000+ repairs completed</span></li>
        <li>{icon('check-circle', size=20)}<span>Licensed &amp; insured</span></li>
        <li>{icon('check-circle', size=20)}<span>Free service call with repair</span></li>
      </ul>
    </div>
    <div class="hero-media reveal">
      <div class="photo">{img('tech-arrival', sizes='(max-width:1000px) 92vw, 560px', loading='eager', fetchpriority='high')}</div>
      <div class="hero-badge">{icon('shield', size=34, cls='', stroke=1.6)}<div><span class="stars">★★★★★</span><b>Licensed &amp; Insured</b><span>CA Lic #{SITE['license']}</span></div></div>
    </div>
  </div>
</section>
{trust_strip(show_count=False)}
{services_tiles()}
{video_section()}
{home_quote_form()}
{steps_section()}
{why_split('fridge-wide')}
{reviews_section()}
{brand_strip()}
{areas_section()}
{home_faq_section()}
{cta_band()}
"""
    desc = ("Same-day appliance repair in Orange County, CA. Licensed & insured technicians for "
            "fridges, washers, dryers, ovens & more. Call (949) 478-0089.")
    return "/index.html", page(
        f"{SITE['name']} | Same-Day Appliance Repair in Orange County, CA",
        desc, "/", body, extra_schema=faq_schema(HOME_FAQ),
    )


# ----------------------------------------------------------------- services
def render_services_index():
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <span>Services</span></div>
  <h1>Appliance Repair Services</h1>
  <p>Licensed, insured, same-day repair for every major appliance and brand across Orange County. Pick your appliance to learn more, or book online in under a minute.</p>
</div></section>
{services_tiles(heading='Our services', title='What we repair', sub='Pick your appliance for common problems, the brands we work on and what a repair usually costs.')}
{steps_section()}
{trust_strip()}
{cta_band()}
"""
    return "/services/index.html", page(
        f"Appliance Repair Services in Orange County | {SITE['name']}",
        "Refrigerator, washer, dryer, dishwasher, oven, microwave and more, same-day appliance repair across Orange County, CA. Licensed & insured. Call (949) 478-0089.",
        "/services/", body,
    )


def cta_row(label, sub="", href="/book/"):
    """A step that follows on from the block just read, rather than a generic button.

    Mobile leads with the call, desktop leads with the form (CSS `order`), and
    main.js swaps the emphasis outside business hours. Nobody should be sent to
    a phone that will not be answered.
    """
    note = f'<p class="cta-inline__sub">{sub}</p>' if sub else ""
    return f"""<div class="cta-inline reveal">
  <p class="cta-inline__lead">{label}</p>{note}
  <div class="cta-inline__btns">
    <a class="btn btn--primary btn--lg cta-call" href="{SITE['phone_href']}">{icon('phone', size=20)} {esc(SITE['phone'])}</a>
    <a class="btn btn--outline btn--lg cta-book" href="{href}">{icon('calendar', size=20)} Request Appointment</a>
  </div>
  <p class="cta-inline__closed">We're closed right now, book online and we'll call you first thing.</p>
</div>"""


def causes_block(s):
    if not s.get("causes"):
        return ""
    rows = "".join(
        f"<tr><td data-label=\"What you see\"><strong>{esc(a)}</strong></td>"
        f"<td data-label=\"Usual cause\">{esc(b)}</td><td data-label=\"What we check\">{esc(c)}</td></tr>"
        for a, b, c in s["causes"]
    )
    return f"""<section class="section"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Likely causes</p>
    <h2>What is usually behind it</h2>
    <p class="lede">The same symptom can have very different causes, and they cost very different amounts. This is what we are actually looking for.</p></div>
  <div class="cause-table"><table>
    <thead><tr><th>What you see</th><th>Usual cause</th><th>What we do</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
</div></section>"""


def pricing_block(s):
    p = s.get("pricing")
    title = esc(p["title"]) if p else "Free service visit with any repair"
    text = esc(p["text"]) if p else (
        "If you decide not to go ahead, the visit is $80. That is the only number we can give "
        "you honestly before we look. The same symptom can be an inexpensive part or an expensive "
        "board, and we are not going to guess at your expense.")
    # The fee is waived on every service once the repair is approved, wine
    # cellars included, so this does not vary by page. It used to drop out
    # whenever a page supplied its own pricing, which left the cellar page
    # quoting $120 beside shared blocks promising a free visit.
    third = "Nothing starts until you say yes, and then the visit is <strong>free</strong>"
    return f"""<section class="section section--surface"><div class="wrap">
  <div class="split">
    <div>
      <p class="eyebrow">What it costs</p>
      <h2>{title}</h2>
      <p class="lede" style="margin-top:14px">{text}</p>
      <ul class="aside-list" style="margin-top:22px;gap:14px">
        <li>{icon('check-circle', size=20)}<span>A licensed technician finds the <strong>actual</strong> cause</span></li>
        <li>{icon('check-circle', size=20)}<span>You get the <strong>full, all-in price</strong> before anything is touched</span></li>
        <li>{icon('check-circle', size=20)}<span>{third}</span></li>
        <li>{icon('check-circle', size=20)}<span>90 days on our labor, a full year on OEM parts</span></li>
      </ul>
    </div>
    <div>{cta_row('Find out what is actually wrong.', 'Most repairs are finished in the same visit.')}</div>
  </div>
</div></section>"""


def maintenance_block(s):
    if not s.get("maintenance"):
        return ""
    cards = "".join(
        f"""<div class="maint-card reveal">
  <div class="maint-card__head"><h3>{esc(tier)}</h3><span class="maint-card__price">${price}</span></div>
  <p>{esc(desc)}</p>
</div>"""
        for tier, price, desc in s["maintenance"]
    )
    return f"""<section class="section"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Fixed price</p>
    <h2>{esc(s['noun'])} maintenance</h2>
    <p class="lede">Not broken, just tired? Maintenance is a flat price, the same for everyone, booked on its own, no diagnosis needed.</p></div>
  <div class="maint-grid">{cards}</div>
  {cta_row('Book maintenance at the price above.')}
</div></section>"""


def gallery_block(s):
    """Photos from real jobs, captioned with what is being done in each.

    Switched off on service and brand pages (owner, 2026-11-21): the strip of
    loosely related job photos read as filler. Job photos live on /our-work/;
    service pages keep only the hero and photos tied to a specific problem.
    The per-page "gallery" data is kept so it can be reused there.
    """
    return ""
    if not s.get("gallery"):
        return ""
    items = "".join(
        f'<figure class="job-shot reveal">{img(slug, sizes="(max-width:700px) 46vw, 280px")}'
        f'<figcaption>{esc(cap)}</figcaption></figure>'
        for slug, cap in s["gallery"]
    )
    return f"""<section class="section"><div class="wrap">
  <div class="section-head"><p class="eyebrow">From our jobs</p>
    <h2>What the work actually looks like</h2>
    <p class="lede">Photos our technicians took on real service calls in Orange County.</p></div>
  <div class="job-gallery">{items}</div>
</div></section>"""


def types_block(s):
    if not s.get("types"):
        return ""
    cards = "".join(
        f'<div class="type-card reveal"><h3>{t}</h3><p>{d}</p></div>'
        for t, d in s["types"]
    )
    return f"""<section class="section section--surface"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Every kind</p>
    <h2>Yes, we work on yours</h2>
    <p class="lede">Including the awkward installs other companies would rather not take on.</p></div>
  <div class="type-grid">{cards}</div>
  {cta_row('Not sure which you have?', 'Send a photo of the model label so we can check parts availability before the visit.', href='#request')}
</div></section>"""


# Max's wording. Leads with free rather than with the fee, and the simple-causes
# sentence is the part that earns trust: a visitor worried about being charged
# $80 to be told the plug was out gets that answered before they call.
DIAGNOSTIC_TERMS = (
    "Your diagnostic visit is free with any repair. Otherwise, it's just $80. "
    "Sometimes it's something simple, like an unplugged cord, a tripped breaker, "
    "a closed water valve, or a child lock left on. We'll take care of it right "
    "there, covered by the $80, with nothing extra to pay."
)
# Short form for under the submit button, where the full paragraph crowds out
# the line about us calling back.
DIAGNOSTIC_SHORT = "Your diagnostic visit is free with any repair. Otherwise, it's just $80."
# Same words, emitted as markup so the first screen can shout the one that
# matters. Split in two: phones show only the lead in the first screen and the
# simple-causes part in its own block just below it. Emitted raw, so nothing
# here may come from user input.
DIAGNOSTIC_LEAD_HTML = (
    "Your diagnostic visit is <b class=\"free\">FREE</b> with any repair. "
    "Otherwise, it's just $80."
)
DIAGNOSTIC_SIMPLE = (
    "Sometimes it's something simple, like an unplugged cord, a tripped breaker, "
    "a closed water valve, or a child lock left on. We'll take care of it right "
    "there, covered by the $80, with nothing extra to pay."
)


def service_request_form(s):
    """Short request form living on the service page itself.

    The appliance is already known from the page, so it is stated rather than
    asked again. Only name and phone are required: this is a request for a call
    back, not a booking, and every extra required field costs leads.
    """
    appliance = s["noun"]
    nxt = f"{SITE['url']}/book/thank-you/?for={quote(appliance)}"
    return f"""<section class="section section--surface" id="request"><div class="wrap">
  <div class="req-grid">
    <form class="form-card" name="request" method="POST" action="{esc(SITE['form_endpoint'])}" data-booking data-lead-form>
      <input type="hidden" name="_next" value="{esc(nxt)}">
      <input type="hidden" name="_subject" value="New {esc(appliance.lower())} request - fortexappliancerepair.com">
      <p class="hp"><label>Don't fill this out: <input name="_gotcha" tabindex="-1" autocomplete="off"></label></p>

      <p class="req-chip">{icon(s['icon'], size=20)}<span><strong>{esc(appliance)} repair</strong></span>
        <a href="/book/">Change</a></p>
      <p class="req-line">Leave your details. We'll call to confirm your appointment.</p>

      <div class="field-row">
        <div class="field"><label for="rq-name">Your name <span class="req">*</span></label>
          <input id="rq-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="rq-phone">Phone <span class="req">*</span></label>
          <input id="rq-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>
      </div>
      <div class="field-row">
        <div class="field"><label for="rq-zip">ZIP code <span class="opt">optional</span></label>
          <input id="rq-zip" name="zip" inputmode="numeric" autocomplete="postal-code" placeholder="92646"></div>
        <div class="field"><label for="rq-issue">What's wrong? <span class="opt">optional</span></label>
          <input id="rq-issue" name="issue" placeholder="e.g. {esc(s.get('form_example') or s['symptoms'][0])}"></div>
      </div>

      <input type="hidden" name="appliance" value="{esc(appliance)}">
      <input type="hidden" name="source_page" value="/services/{s['slug']}/">
      <input type="hidden" name="lead_source" value="Unknown" data-lead-source>
      <input type="hidden" name="contact_method" value="Website Form">
      <input type="hidden" name="landing_page" value="" data-landing-page>
      <input type="hidden" name="ad_params" value="" data-ad-params>
      <button class="btn btn--primary btn--lg btn--block" type="submit">{icon('calendar', size=20)} Request Appointment</button>
      <p class="form-note">We'll call you to confirm availability and your appointment window. {esc(s['pricing']['short'] if s.get('pricing') else DIAGNOSTIC_SHORT)}</p>
    </form>
    <div class="req-aside">
      <p class="eyebrow">Request an appointment</p>
      <h2>We call you back to agree a time</h2>
      <p class="lede" style="margin-top:12px">No account, no full address and no model number needed to get started. Tell us the appliance and how to reach you, and a licensed technician takes it from there.</p>
    </div>
  </div>
</div></section>"""


def _brand_links(slug):
    from .brands import brand_links
    return brand_links(slug)


def render_service(s):
    # A symptom can point at its section further down the page (dryer brief
    # 2026-11-21: the heating items link to #dryer-not-heating).
    links = s.get("symptom_links", {})
    symptoms = "".join(
        f'<li>{icon("check", size=20)}<span>'
        + (f'<a href="{links[x]}">{esc(x)}</a>' if x in links else esc(x))
        + '</span></li>' for x in s["symptoms"]
    )
    # Owner brief 2026-11-21: one line under the symptom list on the microwave
    # page, linking only the story phrase (not a whole symptom) to the story.
    case_line = ""
    if s["slug"] == "microwave-repair":
        c = CASES_BY_SERVICE["microwave-repair"]
        case_line = (f'<p class="case-line">From a recent repair: <a href="#{c["id"]}">'
                     'a microwave that wasn’t heating and was sparking inside</a>.</p>')
    # A page can name its closest neighbours first (wine cooler <-> wine cellar);
    # the rest of the four slots fill from the service order as before.
    first = [SERVICES_BY_SLUG[x] for x in s.get("related", [])]
    related = (first + [x for x in SERVICES
                        if x["slug"] != s["slug"] and x not in first])[:4]
    rel_cards = "".join(
        photo_card(f"/services/{r['slug']}/", r['photo'], r['short'], r['card']) for r in related)
    faqs = s["faqs"]
    price = s.get("pricing")
    lead_html = price["lead_html"] if price else DIAGNOSTIC_LEAD_HTML
    simple = price["simple"] if price else DIAGNOSTIC_SIMPLE
    simple_note = (f'<p class="simple-fix__note">{esc(s["simple_note"])}</p>'
                   if s.get("simple_note") else "")
    body = f"""
<section class="page-hero"><div class="wrap page-hero-grid">
  <div>
    <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <a href="/services/">Services</a> <span>›</span> <span>{esc(s['short'])}</span></div>
    <h1>{esc(s['name'])} in Orange County</h1>
    <p class="hero-lead">{esc(s.get('hero_sub') or s['intro'])}</p>
    <div class="hero-cta">
      <a class="btn btn--primary btn--lg cta-call" href="{SITE['phone_href']}">{icon('phone', size=20)} Call Now</a>
      <a class="btn btn--outline btn--lg cta-book" href="#request">{icon('calendar', size=20)} Request Appointment</a>
    </div>
    <p class="hero-terms">{icon('dollar', size=18)}<span>{lead_html}</span></p>
    <p class="hero-avail">Same-day appointments may be available. Call to check.</p>
    <ul class="hero-proof">
      <li><a href="{SITE['yelp_url']}" target="_blank" rel="noopener nofollow">{stars()} {SITE['yelp_rating']} on Yelp · {SITE['yelp_reviews']} reviews</a></li>
      <li>{icon('shield-plain', size=17)} Licensed CA #{SITE['license']}</li>
      <li>{icon('award', size=17)} 1 year on OEM parts / 90 days labor</li>
    </ul>
  </div>
  <div class="media{' media--portrait' if is_portrait(s['photo']) else ''} reveal">{img(s['photo'], sizes='(max-width:1000px) 90vw, 460px', loading='eager', fetchpriority='high')}</div>
</div></section>
<section class="simple-fix"><div class="wrap">
  <p class="simple-fix__q">What if it's something simple?</p>
  <p>{esc(simple)}</p>{simple_note}
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Common problems</p>
    <h2>Common problems we fix</h2></div>
  <ul class="checks">{symptoms}</ul>
  {case_line}
  {cta_row('Sound like your ' + s['noun'].lower() + '?', 'Same-day appointments may be available. Call to check.', href='#request')}
</div></section>
{service_request_form(s)}
{dryer_problems_section() if s['slug'] == 'dryer-repair' else causes_block(s)}
{service_story_section(s['slug'])}
{_brand_links(s['slug'])}
{gallery_block(s)}
{types_block(s)}
{steps_section(fee=s.get('service_fee', '$80'))}
{why_split(s.get('photo_2', s['photo']), heading='Why choose Fortex for your repair')}
<section class="section section--surface"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">FAQ</p><h2>{esc(s['noun'])} repair FAQs</h2></div>
  <div style="display:flex;justify-content:center">{faq_block(faqs)}</div>
  {cta_row('Still not sure?', 'Call and describe it. We will tell you straight whether it is worth fixing.', href='#request')}
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">More services</p><h2>We fix these too</h2></div>
  <div class="cards grid-4">{rel_cards}</div>
</div></section>
{cta_band(heading=f"Need your {s['noun'].lower()} repaired today?", book_href="#request")}
"""
    svc_schema = {
        "@context": "https://schema.org", "@type": "Service",
        "serviceType": s["name"], "provider": {"@id": SITE["url"] + "/#business"},
        "areaServed": SITE["region"],
        "name": f"{s['name']} in Orange County",
    }
    return f"/services/{s['slug']}/index.html", page(
        f"{s['name']} in Orange County, CA | {SITE['name']}",
        s.get("meta_desc") or f"Same-day {s['noun'].lower()} repair in Orange County. Licensed & insured Fortex technicians, upfront pricing, 1-year OEM parts warranty. Call (949) 478-0089.",
        f"/services/{s['slug']}/", body,
        extra_schema=[svc_schema, faq_schema(faqs)], og_image=s["photo"],
        book_href="#request",
    )


# ----------------------------------------------------------------- areas
def render_areas_index():
    # City list beside the map, no photos. The old photo cards carried a stock
    # image per city that said nothing about the city and pushed the useful
    # content — which city, and is it near me — below the fold.
    rows = ""
    for c in CITIES:
        rows += f"""<li><a href="/areas/{c['slug']}/">
  <span class="ci">{icon('pin', size=18)}</span>
  <span class="cd"><b>{esc(c['name'])}</b><span>{esc(c['blurb'])}</span></span>
  <span class="ca">{icon('arrow-right', size=18)}</span></a></li>"""
    # Nearby cities are plain text: they have no pages of their own, and linking
    # them all to /book/ looked like a link to a city page and wasn't one.
    near = " · ".join(esc(n) for n in NEARBY)
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <span>Service Areas</span></div>
  <h1>Appliance Repair Across Orange County</h1>
  <p>Local, licensed technicians serving cities throughout Orange County with same-day and next-day appointments. Find your city below.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="areas-split">
    <div class="areas-col">
      <h2>Cities we cover</h2>
      <ul class="city-list">{rows}</ul>
      <div class="nearby">
        <h3>Also serving nearby</h3>
        <p>{near}</p>
        <a class="btn btn--outline" href="/book/">{icon('calendar', size=18)} Book a repair</a>
      </div>
    </div>
    <div class="areas-map">{coverage_map()}</div>
  </div>
</div></section>
{trust_strip()}
{cta_band()}
"""
    return "/areas/index.html", page(
        f"Appliance Repair Service Areas in Orange County | {SITE['name']}",
        "Fortex provides same-day appliance repair across Orange County, Irvine, Huntington Beach, Anaheim, Santa Ana, Yorba Linda and nearby cities. Call (949) 478-0089.",
        "/areas/", body,
    )


def city_request_form(c, p):
    """Short request form for a city page.

    Same Formspree endpoint, lead tracking and submit handling as the service
    page form (data-booking). The appliance is unknown here, so it is a required
    dropdown; ZIP and the problem stay optional. city is page context only, not
    a confirmed customer address.
    """
    opts = "".join(f"<option>{esc(label)}</option>" for label, _ic in BOOKING_APPLIANCES)
    nxt = f"{SITE['url']}/book/thank-you/"
    return f"""<section class="section section--surface" id="request"><div class="wrap">
  <div class="req-grid">
    <form class="form-card" name="request" method="POST" action="{esc(SITE['form_endpoint'])}" data-booking data-lead-form>
      <input type="hidden" name="_next" value="{esc(nxt)}">
      <input type="hidden" name="_subject" value="New request from the {esc(c['name'])} page - fortexappliancerepair.com">
      <p class="hp"><label>Don't fill this out: <input name="_gotcha" tabindex="-1" autocomplete="off"></label></p>

      <div class="field"><label for="cr-appl">Appliance <span class="req">*</span></label>
        <select id="cr-appl" name="appliance" required><option value="" disabled selected>Choose…</option>{opts}</select></div>
      <div class="field-row">
        <div class="field"><label for="cr-name">Your name <span class="req">*</span></label>
          <input id="cr-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="cr-phone">Phone <span class="req">*</span></label>
          <input id="cr-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>
      </div>
      <div class="field-row">
        <div class="field"><label for="cr-zip">ZIP code <span class="opt">optional</span></label>
          <input id="cr-zip" name="zip" inputmode="numeric" autocomplete="postal-code" placeholder="{esc(p['zip_placeholder'])}"></div>
        <div class="field"><label for="cr-issue">What's wrong? <span class="opt">optional</span></label>
          <input id="cr-issue" name="issue" placeholder="e.g. Not cooling, or won't drain"></div>
      </div>

      <input type="hidden" name="city" value="{esc(c['name'])}">
      <input type="hidden" name="source_page" value="/areas/{c['slug']}/">
      <input type="hidden" name="lead_source" value="Unknown" data-lead-source>
      <input type="hidden" name="contact_method" value="Website Form">
      <input type="hidden" name="landing_page" value="" data-landing-page>
      <input type="hidden" name="ad_params" value="" data-ad-params>
      <button class="btn btn--primary btn--lg btn--block" type="submit">{icon('calendar', size=20)} Request Appointment</button>
      <p class="form-note">{esc(p['form_note'])}</p>
    </form>
    <div class="req-aside">
      <p class="eyebrow">Request an appointment</p>
      <h2>{esc(p['form_h2'])}</h2>
      <p class="lede" style="margin-top:12px">{esc(p['form_lead'])}</p>
    </div>
  </div>
</div></section>"""


def render_city_page(c, p):
    """City page with its own copy (CITY_PAGES), not the shared template.

    Order follows the brief: the call/request buttons first, then a short
    area note, what we fix and the terms, then the form, and the longer
    material (steps, FAQ, reviews, map) below it so a phone visitor reaches
    the form without scrolling through every SEO block.
    """
    def paras(items):
        return "".join(f"<p>{esc(x)}</p>" for x in items)

    trust = "".join(f"<li>{icon('check-circle', size=17)} {esc(t)}</li>" for t in p["trust"])
    groups = ""
    for ic, title, text, links in p["services"]:
        lk = " · ".join(f'<a href="{href}">{esc(label)}</a>' for label, href in links)
        groups += f"""<div class="step city-svc reveal">
  <div class="ic" style="position:static;margin-bottom:12px">{icon(ic, size=24)}</div>
  <h3 style="margin-top:0">{esc(title)}</h3><p>{esc(text)}</p>
  <p class="city-links" style="margin-top:10px;font-weight:600">{lk}</p>
</div>"""
    steps = ""
    if p["steps"]:
        items = "".join(
            f'<div class="step reveal"><div class="n">{i}</div><p style="margin-top:10px">{esc(t)}</p></div>'
            for i, t in enumerate(p["steps"], 1)
        )
        steps = f"""<section class="section"><div class="wrap">
  <div class="section-head center"><h2>{esc(p['steps_h2'])}</h2></div>
  <div class="steps">{items}</div>
</div></section>"""
    extra = ""
    if p["extra"]:
        h2, items = p["extra"]
        extra = f"""<section class="section"><div class="wrap">
  <div class="prose"><h2 style="margin-top:0">{esc(h2)}</h2>{paras(items)}</div>
</div></section>"""
    about_h2, about = p["about"]
    terms_h2, terms = p["terms"]
    near_q, near_label, near_href = p["nearby"]
    photo, photo2 = p["photos"]
    body = f"""
<section class="page-hero"><div class="wrap page-hero-grid">
  <div>
    <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <a href="/areas/">Service Areas</a> <span>›</span> <span>{esc(c['name'])}</span></div>
    <h1>Appliance Repair in {esc(c['name'])}, CA</h1>
    <p class="hero-lead">{esc(p['intro'])}</p>
    <div class="hero-cta">
      <a class="btn btn--primary btn--lg cta-book" href="#request">{icon('calendar', size=20)} Request Appointment</a>
      <a class="btn btn--outline btn--lg cta-call" href="{SITE['phone_href']}">{icon('phone', size=20)} Call {esc(SITE['phone'])}</a>
    </div>
    <p class="hero-avail">{esc(p['micro'])}</p>
    <ul class="hero-proof">{trust}</ul>
  </div>
  <div class="media reveal">{img(photo, sizes='(max-width:1000px) 90vw, 460px', loading='eager')}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="split">
    <div class="prose"><h2 style="margin-top:0">{esc(about_h2)}</h2>{paras(about)}</div>
    <div class="media city-photo2 reveal">{img(photo2, sizes='(max-width:1000px) 90vw, 460px')}</div>
  </div>
</div></section>
<section class="section section--surface"><div class="wrap">
  <div class="section-head center"><h2>{esc(p['services_h2'])}</h2></div>
  <div class="cards {'grid-2' if len(p['services']) % 3 == 1 else 'grid-3'}">{groups}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="prose"><h2 style="margin-top:0">{esc(terms_h2)}</h2>{paras(terms)}</div>
</div></section>
{city_request_form(c, p)}
{steps}
{extra}
<section class="section section--surface"><div class="wrap">
  <div class="section-head center"><h2>{esc(p['faq_h2'])}</h2></div>
  <div style="display:flex;justify-content:center">{faq_block(p['faqs'])}</div>
</div></section>
{reviews_section(REVIEWS[:3], heading='What customers say about Fortex')}
<section class="section"><div class="wrap">
  <div class="section-head center" style="margin-bottom:32px"><p class="eyebrow">Coverage</p>
    <h2>Our Orange County service area</h2></div>
  {coverage_map()}
  <p class="center" style="margin-top:24px">{esc(near_q)} <a href="{near_href}">{esc(near_label)}</a>.</p>
</div></section>
{cta_band(heading=f"Appliance trouble in {c['name']}?", book_href="#request")}
"""
    return f"/areas/{c['slug']}/index.html", page(
        p["title"], p["desc"], f"/areas/{c['slug']}/", body,
        extra_schema=faq_schema(p["faqs"]), og_image=photo, book_href="#request",
    )


def render_city(c):
    if c["slug"] in CITY_PAGES:
        return render_city_page(c, CITY_PAGES[c["slug"]])
    svc = ""
    for s in SERVICES:
        svc += f"""<a class="svc-card reveal" href="/services/{s['slug']}/">
  <div class="ic">{icon(s['icon'], size=28)}</div><h3>{esc(s['short'])}</h3>
  <p>{esc(s['card'])}</p><span class="more">Learn more {icon('arrow-right', size=16)}</span></a>"""
    faqs = [
        (f"Do you offer same-day appliance repair in {c['name']}?",
         f"Yes. We schedule same-day and next-day appointments throughout {c['name']} and the surrounding area whenever possible. Call or text early for the best availability."),
        HOME_FAQ[1], HOME_FAQ[3], HOME_FAQ[4],
    ]
    body = f"""
<section class="page-hero"><div class="wrap page-hero-grid">
  <div>
    <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <a href="/areas/">Service Areas</a> <span>›</span> <span>{esc(c['name'])}</span></div>
    <h1>Appliance Repair in {esc(c['name'])}, CA</h1>
    <p>{esc(c['blurb'])} Licensed, insured, and backed by a 1-year warranty on OEM parts.</p>
    <div class="hero-cta">
      <a class="btn btn--primary btn--lg" href="/book/">{icon('calendar', size=20)} Book Online</a>
      <a class="btn btn--outline btn--lg" href="{SITE['phone_href']}">{icon('phone', size=20)} {esc(SITE['phone'])}</a>
    </div>
  </div>
  <div class="media reveal">{img(c['photo'], sizes='(max-width:1000px) 90vw, 460px', loading='eager')}</div>
</div></section>
{trust_strip()}
<section class="section"><div class="wrap">
  <div class="prose">
    <h2>Your local {esc(c['name'])} appliance repair team</h2>
    <p>When an appliance breaks down in {esc(c['name'])}, you need a technician who can get there fast and fix it right the first time. Fortex Appliance Repair serves homeowners across {esc(c['name'])}, including {esc(c['areas'])}, with same-day and next-day service on every major brand.</p>
    <p>Every repair includes an honest diagnostic and an upfront, all-in price before any work begins. The service call is free when you approve the repair, and we back our work with a full year on original manufacturer (OEM) parts and 90 days on our labor. Licensed (CA #{SITE['license']}) and fully insured.</p>
  </div>
</div></section>
<section class="section section--surface"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">Services in {esc(c['name'])}</p>
    <h2>Every major appliance, repaired</h2></div>
  <div class="cards grid-4">{svc}</div>
</div></section>
{steps_section()}
{reviews_section(REVIEWS[:3], heading=f'{c["name"]} reviews')}
<section class="section"><div class="wrap">
  <div class="section-head center"><p class="eyebrow">FAQ</p><h2>{esc(c['name'])} appliance repair FAQs</h2></div>
  <div style="display:flex;justify-content:center">{faq_block(faqs)}</div>
</div></section>
<section class="section section--surface"><div class="wrap">
  <div class="section-head center" style="margin-bottom:32px"><p class="eyebrow">Coverage</p>
    <h2>{esc(c['name'])} and everywhere around it</h2>
    <p class="lede">We cover {esc(c['name'])} daily, along with the neighbouring cities below.</p></div>
  {coverage_map()}
</div></section>
{cta_band(heading=f"Appliance trouble in {c['name']}?")}
"""
    return f"/areas/{c['slug']}/index.html", page(
        f"Appliance Repair in {c['name']}, CA | {SITE['name']}",
        f"Same-day appliance repair in {c['name']}, CA. Licensed & insured technicians for fridges, washers, dryers, ovens & more. Call (949) 478-0089.",
        f"/areas/{c['slug']}/", body,
        extra_schema=faq_schema(faqs), og_image=c["photo"],
    )


# ----------------------------------------------------------------- how it works
def render_how():
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <span>How It Works</span></div>
  <h1>How Fortex Works</h1>
  <p>Getting a broken appliance fixed should be simple. Here's exactly what to expect from your first call to a fully working appliance, with no surprises along the way.</p>
</div></section>
{steps_section(sub='No call-center runaround and no surprise fees. Just a fast, honest, warrantied repair.')}
{video_section()}
{why_split('toolbag-shoecovers', heading='What makes a Fortex visit different')}
<section class="section section--surface"><div class="wrap">
  <div class="split">
    <div>
      <p class="eyebrow">The diagnostic</p>
      <h2>Free service call with your repair</h2>
      <div class="prose" style="margin-top:18px">
        <p>Every visit starts with a thorough diagnostic. Your technician inspects the appliance, identifies the true root cause, and explains it in plain language, then gives you a clear, all-in price.</p>
        <p>If you approve the repair, the service call is free. There are no hidden fees and no pressure. We carry common parts, and many repairs are finished in that same visit. Model-specific parts are ordered, and we tell you the timing with the price.</p>
      </div>
    </div>
    <div class="media reveal">{img('diagnostic-meter', sizes='(max-width:1000px) 90vw, 520px')}</div>
  </div>
</div></section>
{stats_band()}
{home_faq_section()}
{cta_band()}
"""
    return "/how-it-works/index.html", page(
        f"How It Works | {SITE['name']}",
        "Easy scheduling, an upfront all-in price before any work, and a 1-year OEM parts warranty. See exactly how Fortex Appliance Repair works in Orange County. Call (949) 478-0089.",
        "/how-it-works/", body, og_image="diagnostic-meter",
    )


# ----------------------------------------------------------------- about
def render_about():
    body = f"""
<section class="page-hero"><div class="wrap page-hero-grid">
  <div>
    <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <span>About</span></div>
    <h1>Your trusted Orange County appliance experts</h1>
    <p>Fortex Appliance Repair is a local, licensed, family-minded company built on one idea: fix it right, charge fairly, and treat every home with respect.</p>
    <div class="hero-cta">
      <a class="btn btn--primary btn--lg" href="/book/">{icon('calendar', size=20)} Book a Repair</a>
      <a class="btn btn--outline btn--lg" href="{SITE['phone_href']}">{icon('phone', size=20)} {esc(SITE['phone'])}</a>
    </div>
  </div>
  <div class="media reveal">{img('tech-portrait', sizes='(max-width:1000px) 90vw, 460px', loading='eager')}</div>
</div></section>
{trust_strip()}
<section class="section"><div class="wrap">
  <div class="prose" style="max-width:760px;margin-inline:auto">
    <p class="eyebrow">Our story</p>
    <h2>Built on honest, reliable service</h2>
    <p>We started Fortex Appliance Repair to do appliance service the way it should be done. No call-center runaround, no inflated quotes, no mystery fees, just experienced technicians who show up on time, diagnose honestly, and stand behind their work.</p>
    <p>Today we've completed more than 2,000 repairs across Orange County and earned a 4.9-star reputation on Yelp and Google. We repair every major brand, from everyday Whirlpool and Samsung units to high-end Sub-Zero and Viking built-ins.</p>
    <p>Whether it's a fridge that quit on a Saturday or a dryer that's been slow for weeks, our goal is the same: get your home running again quickly, and earn a customer for life.</p>
  </div>
</div></section>
{why_split('tech-arrival', heading='What we stand for')}
{stats_band()}
{reviews_section()}
{cta_band()}
"""
    return "/about/index.html", page(
        f"About Us | {SITE['name']}",
        "Fortex Appliance Repair is a licensed, insured, top-rated appliance repair company serving Orange County, CA with 2,000+ completed repairs. Honest pricing, warrantied work.",
        "/about/", body, og_image="tech-portrait",
    )


# ----------------------------------------------------------------- reviews
def render_reviews():
    cards = "".join(review_card(r) for r in REVIEWS) if REVIEWS else source_panel()
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <span>Reviews</span></div>
  <h1>Rated 4.9 Across Orange County</h1>
  <p>We've earned {SITE['yelp_reviews']} reviews on Yelp and {SITE['google_reviews']} more on Google by doing right by our customers. Every visit, every time.</p>
  <div class="rating-summary" style="justify-content:flex-start">
    <a class="rating-pill" href="{SITE['yelp_url']}" target="_blank" rel="noopener nofollow">{stars()} <b>{SITE['yelp_rating']}</b> on Yelp · {SITE['yelp_reviews']} reviews</a>
    <a class="rating-pill" href="{SITE['google_url']}" target="_blank" rel="noopener nofollow">{stars()} <b>{SITE['google_rating']}</b> on Google</a>
  </div>
</div></section>
<section class="section"><div class="wrap">
  {cards}
  <div class="center" style="margin-top:32px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
    <a class="btn btn--outline" href="{SITE['yelp_url']}" target="_blank" rel="noopener nofollow">{stars()} Read all {SITE['yelp_reviews']} on Yelp</a>
    <a class="btn btn--outline" href="{SITE['google_url']}" target="_blank" rel="noopener nofollow">{stars()} See our Google reviews</a>
  </div>
</div></section>
{brand_strip()}
{cta_band()}
"""
    # No page-specific schema here. This block used to carry a second
    # HVACBusiness with its own aggregateRating alongside the one every page
    # already emits, which is exactly what Search Console flagged as "Review has
    # multiple aggregate ratings". With the ratings and the review array both
    # gone it held nothing the base schema does not already say.
    return "/reviews/index.html", page(
        f"Reviews | {SITE['name']}",
        f"Read customer reviews for Fortex Appliance Repair from homeowners across Orange County. {SITE['yelp_reviews']} Yelp reviews and {SITE['google_reviews']} on Google.",
        "/reviews/", body,
    )


# ----------------------------------------------------------------- booking
def render_book():
    appls = ""
    for label, ic in BOOKING_APPLIANCES:
        appls += f"""<label class="choice">{icon(ic, size=26)}<span>{esc(label)}</span>
  <input type="radio" name="appliance" value="{esc(label)}" required></label>"""
    # On phones a dropdown replaces the ten tiles so name and phone sit on the
    # first screen. Both carry name="appliance"; main.js disables whichever is
    # hidden so only one is validated and submitted. Without JS the select
    # stays disabled and hidden, and the tiles work as before.
    sel_opts = "".join(f"<option>{esc(label)}</option>" for label, _ic in BOOKING_APPLIANCES)
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <span>Book Online</span></div>
  <h1>Book Your Repair</h1>
  <p>Tell us what's going on and we'll confirm your same-day or next-day appointment. Takes about 60 seconds, or call <a href="{SITE['phone_href']}" style="color:var(--red);font-weight:700">{esc(SITE['phone'])}</a>.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="booking">
    <form class="form-card" name="booking" method="POST"
          action="{esc(SITE['form_endpoint'])}" data-booking>
      <input type="hidden" name="_next" value="{esc(SITE['url'])}/book/thank-you/">
      <input type="hidden" name="_subject" value="New booking request, fortexappliancerepair.com">
      <p class="hp"><label>Don't fill this out: <input name="_gotcha" tabindex="-1" autocomplete="off"></label></p>

      <div class="field">
        <label for="appliance-select">Which appliance needs repair? <span class="req">*</span></label>
        <div class="choice-grid">{appls}</div>
        <select id="appliance-select" class="choice-select" name="appliance" required disabled data-appliance-select>
          <option value="" disabled selected>Choose…</option>{sel_opts}</select>
      </div>
      <div class="field-row">
        <div class="field"><label for="name">Your name <span class="req">*</span></label>
          <input id="name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="phone">Phone <span class="req">*</span></label>
          <input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>
      </div>
      <div class="field">
        <label for="issue">What's the problem? <span class="req">*</span></label>
        <textarea id="issue" name="issue" placeholder="e.g. Refrigerator isn't cooling and is making a buzzing noise" required></textarea>
      </div>
      <div class="field-row">
        <div class="field"><label for="city">City</label>
          <input id="city" name="city" autocomplete="address-level2" placeholder="Irvine"></div>
        <div class="field"><label for="zip">ZIP code</label>
          <input id="zip" name="zip" inputmode="numeric" autocomplete="postal-code" placeholder="92602"></div>
      </div>
      <div class="field-row">
        <div class="field"><label for="day">Preferred day</label>
          <select id="day" name="preferred_day">
            <option>As soon as possible</option><option>Today</option><option>Tomorrow</option>
            <option>This week</option><option>Specific date (note below)</option></select></div>
        <div class="field"><label for="time">Preferred time</label>
          <select id="time" name="preferred_time">
            <option>Anytime</option><option>Morning (9am–12pm)</option>
            <option>Afternoon (12–3pm)</option><option>Late afternoon (3–6pm)</option></select></div>
      </div>
      {heard_about('b-')}
      {sms_consent('b-', '/book/')}
      <input type="hidden" name="lead_source" value="Unknown" data-lead-source>
      <input type="hidden" name="contact_method" value="Website Form">
      <input type="hidden" name="landing_page" value="" data-landing-page>
      <input type="hidden" name="ad_params" value="" data-ad-params>
      <button class="btn btn--primary btn--lg btn--block" type="submit">{icon('calendar', size=20)} Request My Appointment</button>
      <p class="form-note">By submitting you agree to be contacted about your repair. We never share your info.</p>
    </form>

    <aside class="form-aside">
      <div class="aside-card">
        <h3>Why book with Fortex</h3>
        <ul class="aside-list">
          <li>{icon('check-circle', size=20)}<span><strong>Same-day &amp; next-day</strong> appointments across Orange County</span></li>
          <li>{icon('check-circle', size=20)}<span><strong>Free service call</strong> with any completed repair</span></li>
          <li>{icon('check-circle', size=20)}<span><strong>Upfront pricing</strong>, approved before any work begins</span></li>
          <li>{icon('check-circle', size=20)}<span><strong>1-year warranty on OEM parts</strong> / 90-day labor</span></li>
          <li>{icon('check-circle', size=20)}<span>Licensed CA #{SITE['license']} &amp; fully insured</span></li>
        </ul>
      </div>
      <div class="aside-card" style="background:#fff;border:1.5px solid var(--line);box-shadow:var(--shadow-sm)">
        <h3>Prefer to call or text?</h3>
        <p style="margin-bottom:16px;font-size:.95rem;color:var(--muted)">We're happy to help and answer your questions.</p>
        <a class="btn btn--primary btn--block" href="{SITE['phone_href']}">{icon('phone', size=18)} {esc(SITE['phone'])}</a>
        <a class="btn btn--outline btn--block" style="margin-top:10px" href="{SITE['sms_href']}" data-calltrk-noswap>{icon('chat', size=18)} Text Us</a>
      </div>
    </aside>
  </div>
</div></section>
"""
    return "/book/index.html", page(
        f"Book Online | {SITE['name']}",
        "Book your Orange County appliance repair online in 60 seconds. Same-day & next-day appointments, free service call with repair. Or call (949) 478-0089.",
        "/book/", body,
    )


def render_thankyou():
    """Confirms a request was received, not that a visit is booked.

    The appliance comes back on the query string so the page can name it; the
    step after this is a phone call, and saying otherwise is how a customer
    ends up expecting a technician nobody scheduled.
    """
    body = f"""
<section class="section" style="padding-block:clamp(52px,8vw,96px)"><div class="wrap">
  <div class="ty-card">
    <div class="ty-ic">{icon('check-circle', size=44, stroke=2)}</div>
    <h1>Request received</h1>
    <p class="ty-what">We have your <strong data-ty-appliance>appliance</strong> repair request.</p>

    <ol class="ty-steps">
      <li><span class="n">1</span><span><strong>Done</strong> &mdash; we have your details.</span></li>
      <li><span class="n">2</span><span><strong>We call you</strong> to confirm availability and agree your appointment window.
        <em class="ty-when">Usually within business hours: Mon&ndash;Sat 9am&ndash;6pm.</em>
        <em class="ty-when ty-when--closed">We are closed right now, so this will be first thing on our next working morning.</em></span></li>
      <li><span class="n">3</span><span><strong>Technician arrives</strong> in the window you agreed, diagnoses the fault and gives you the full price before any work starts.</span></li>
    </ol>

    <p class="ty-note">Nothing is booked until we have spoken. If you would rather not wait for our call, reach us directly.</p>
    <div class="hero-cta" style="margin-top:20px">
      <a class="btn btn--primary btn--lg" href="{SITE['phone_href']}">{icon('phone', size=20)} {esc(SITE['phone'])}</a>
      <a class="btn btn--outline btn--lg" href="{SITE['sms_href']}" data-calltrk-noswap>{icon('chat', size=20)} Text us</a>
    </div>
  </div>
</div></section>
<script>
/* Lead conversions. Counted only for a lead id the form put on this URL after
   Formspree accepted the submission, and only once per id: a direct visit has
   no id and counts nothing, a reload repeats an id already counted, and a
   second real request arrives with a new id and counts again. The id also
   goes to Google Ads as transaction_id so Ads drops any duplicate itself. */
(function () {{
  var q = new URLSearchParams(location.search);
  var lid = (q.get("lid") || "").replace(/[^A-Za-z0-9]/g, "").slice(0, 32);
  if (!lid) return;
  var k = "fx_leads_counted", seen = [];
  try {{ seen = JSON.parse(localStorage.getItem(k) || "[]"); }} catch (e) {{}}
  if (seen.indexOf(lid) >= 0) return;
  seen.push(lid);
  try {{ localStorage.setItem(k, JSON.stringify(seen.slice(-20))); }} catch (e) {{}}
  if (window.oaiq) oaiq("measure", "lead_created", {{ type: "customer_action" }});
  if (!window.gtag) return;
  var ga = "{esc(SITE.get('google_analytics_id', ''))}";
  if (ga) gtag("event", "generate_lead", {{
    send_to: ga, lead_id: lid, appliance: q.get("for") || "unknown"
  }});
  var ads = "{esc(SITE.get('google_ads_lead_send_to', ''))}";
  if (ads) gtag("event", "conversion", {{ send_to: ads, transaction_id: lid }});
}})();
</script>
"""
    return "/book/thank-you/index.html", page(
        f"Request received | {SITE['name']}",
        "We have your appliance repair request. A Fortex team member will call to confirm your appointment window.",
        "/book/thank-you/", body, noindex=True,
    )


# NOTE: standard boilerplate — owner should have these reviewed by counsel.
def _legal_page(slug, title, eyebrow, blocks, desc):
    body_blocks = "".join(blocks)
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="breadcrumb"><a href="/">Home</a> <span>›</span> <span>{esc(eyebrow)}</span></div>
  <h1>{esc(title)}</h1>
  <p>Last updated: June 2026</p>
</div></section>
<section class="section"><div class="wrap"><div class="prose">{body_blocks}</div></div></section>
"""
    return f"/{slug}/index.html", page(f"{title} | {SITE['name']}", desc, f"/{slug}/", body)


def render_privacy():
    p = SITE["phone"]
    e = SITE["email"]
    blocks = [
        f"<p>Fortex Appliance Repair (“Fortex,” “we,” “us”) respects your privacy. This policy explains what information we collect when you contact us or use this website, and how we use it.</p>",
        "<h2>Information we collect</h2>",
        "<p>We collect the information you provide when you book a repair, request a quote, call, or text us, such as your name, phone number, email address, service address, and details about your appliance and the problem. We also collect basic, non-identifying website analytics (such as pages visited).</p>",
        "<h3>Information Collected Through SMS</h3>",
        "<p>When you communicate with us by text message, we may collect your mobile phone number, the content of your messages, photos or other information you send, message timestamps, delivery information, and records related to your consent or opt-out preferences.</p>",
        "<h2>How we use your information</h2>",
        "<ul><li>To schedule, perform, and follow up on your appliance repair</li><li>To contact you about your request, appointment, or estimate</li><li>To improve our services and website</li></ul>",
        "<h3>How We Use SMS Information</h3>",
        "<p>We use information received through SMS to respond to customer inquiries, provide service and pricing information, request appliance details, schedule or reschedule appointments, coordinate diagnostic and repair services, provide parts and return-visit updates, maintain service records, and comply with applicable legal and carrier requirements.</p>",
        "<h2>Text messages</h2>",
        "<p>When a customer initiates a text conversation with Fortex Appliance Repair or otherwise agrees to receive text messages from us, we may send conversational and customer-care messages related to the customer's appliance service request.</p>",
        "<p>These messages may include responses to service inquiries, pricing or diagnostic-fee information, requests for appliance photos or model-number information, appointment scheduling or rescheduling, appointment confirmations, repair updates, parts updates, and return-visit coordination.</p>",
        "<p>Message frequency varies depending on the customer's service request and conversation. Message and data rates may apply. Customers may reply <strong>STOP</strong> at any time to opt out of further text messages and may reply <strong>HELP</strong> for assistance. A customer who opts out may receive one final message confirming the opt-out request.</p>",
        "<p>Consent to receive text messages is not a condition of purchasing goods or services from Fortex Appliance Repair.</p>",
        "<p>For additional information about our text messaging practices, please review our <a href=\"/terms/\">Terms &amp; Conditions</a>.</p>",
        "<h2>How we share information</h2>",
        "<p>We do not sell your personal information. We share it only as needed to perform your service (for example, with parts suppliers) or when required by law.</p>",
        "<h3>SMS Data Sharing</h3>",
        "<p>No mobile opt-in information or text message consent is shared with third parties or affiliates.</p>",
        "<p>We may use service providers solely to operate our communications, scheduling, customer-management, or message-delivery systems. Such providers may process information only on our behalf and are not permitted to use mobile opt-in information or text message consent for their own marketing or promotional purposes.</p>",
        "<h2>Your choices</h2>",
        f"<p>You may ask us to review, update, or delete the information we hold about you by emailing <a href=\"mailto:{esc(e)}\">{esc(e)}</a> or calling {esc(p)}.</p>",
        "<h2>Contact us</h2>",
        f"<p>Fortex Appliance Repair · Huntington Beach, CA · {esc(p)} · <a href=\"mailto:{esc(e)}\">{esc(e)}</a></p>",
    ]
    return _legal_page("privacy", "Privacy Policy", "Privacy", blocks,
                       "Fortex Appliance Repair privacy policy, what information we collect and how we use it.")


def render_terms():
    p = SITE["phone"]
    blocks = [
        "<p>These terms govern your use of the Fortex Appliance Repair website and our repair services. By booking a service, you agree to these terms.</p>",
        "<h2>Our services</h2>",
        "<p>Fortex provides residential and commercial appliance repair across Orange County, CA. Every visit begins with a diagnostic to identify the problem and provide a price.</p>",
        "<h2>Estimates &amp; pricing</h2>",
        "<p>We provide an upfront, all-in price before any repair work begins. The service-call fee is waived when you approve and complete the repair. You are responsible for the quoted price only after you approve the work.</p>",
        "<h2>Warranty</h2>",
        "<p>Our labor carries a 90-day warranty on every completed repair. Original manufacturer (OEM) parts carry a full year. We tell you which parts are being fitted before you approve the work, using OEM parts by default. When a lower-cost aftermarket part would do the job without losing quality, we offer it and you decide. The warranty covers the specific repair performed and does not cover new, unrelated faults or damage caused by misuse.</p>",
        "<h2>Payment</h2>",
        "<p>Payment is due upon completion of the repair. We accept major credit cards (Visa, Mastercard, American Express, Discover) and other methods as agreed.</p>",
        "<h2>Scheduling &amp; cancellations</h2>",
        f"<p>Appointment windows are estimates and may shift due to earlier jobs; we'll keep you updated by call or text. To reschedule or cancel, please contact us at {esc(p)} as early as possible.</p>",
        "<h2>Limitation of liability</h2>",
        "<p>To the fullest extent permitted by law, Fortex's liability for any claim related to our services is limited to the amount paid for the specific repair. We are not liable for indirect or consequential damages.</p>",
        "<h2>SMS Terms and Conditions</h2>",
        "<h3>Program Description</h3>",
        "<p>When you initiate a text conversation with Fortex Appliance Repair or otherwise consent to receive text messages from us, you agree to receive conversational and customer-care SMS messages related to your appliance service request.</p>",
        "<p>Messages may include responses to inquiries, service and pricing information, diagnostic-fee information, requests for appliance photos or model-number information, appointment scheduling and rescheduling, appointment confirmations, repair updates, parts updates, and return-visit coordination.</p>",
        "<p>Fortex Appliance Repair does not use this SMS program for recurring bulk promotional or marketing messages.</p>",
        "<h3>Message Frequency</h3>",
        "<p>Message frequency varies depending on your service request and the ongoing conversation.</p>",
        "<h3>Message and Data Rates</h3>",
        "<p>Message and data rates may apply according to your mobile carrier and service plan.</p>",
        "<h3>Opt-Out Instructions</h3>",
        "<p>You may opt out at any time by replying <strong>STOP</strong> to a message from Fortex Appliance Repair. After you send STOP, you may receive one final confirmation message. No additional SMS messages will be sent unless you later initiate a new conversation or provide consent again.</p>",
        "<h3>Help and Support</h3>",
        f"<p>Reply <strong>HELP</strong> for assistance, or contact Fortex Appliance Repair at <strong>{esc(p)}</strong>.</p>",
        "<h3>Consent Is Not a Condition of Purchase</h3>",
        "<p>Consent to receive text messages is not a condition of purchasing any goods or services from Fortex Appliance Repair.</p>",
        "<h3>Carrier Disclaimer</h3>",
        "<p>Mobile carriers are not responsible for delayed or undelivered messages.</p>",
        "<h3>Privacy</h3>",
        "<p>Our handling of personal information, mobile phone numbers, SMS consent, and text-message data is described in our <a href=\"/privacy/\">Privacy Policy</a>.</p>",
        "<h2>Governing law</h2>",
        "<p>These terms are governed by the laws of the State of California.</p>",
        "<h2>Contact us</h2>",
        f"<p>Questions about these terms? Call {esc(p)}.</p>",
    ]
    return _legal_page("terms", "Terms of Use", "Terms", blocks,
                       "Fortex Appliance Repair terms of use, pricing, and warranty terms.")


def render_404():
    body = f"""
<section class="section" style="padding-block:clamp(60px,10vw,120px)"><div class="wrap center">
  <p class="eyebrow">404</p>
  <h1>We couldn't find that page</h1>
  <p class="lede" style="margin:16px auto 0">The page may have moved. Let's get you back on track, or book a repair in 60 seconds.</p>
  <div class="hero-cta" style="justify-content:center;margin-top:30px">
    <a class="btn btn--primary btn--lg" href="/">Back to Home</a>
    <a class="btn btn--outline btn--lg" href="/services/">Browse Services</a>
  </div>
</div></section>
"""
    return "/404.html", page(f"Page Not Found | {SITE['name']}", "Page not found.", "/404.html", body)


# ----------------------------------------------------------------- all pages
def all_pages():
    from .extra_pages import render_areas, render_our_work
    pages = [
        render_home(), render_services_index(), render_areas(), render_our_work(),
        render_how(), render_about(), render_reviews(),
        render_book(), render_thankyou(), render_404(),
        render_privacy(), render_terms(),
    ]
    pages += [render_service(s) for s in SERVICES]
    from .brands import brand_pages
    pages += brand_pages()
    return pages
