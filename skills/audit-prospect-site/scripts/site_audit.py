#!/usr/bin/env python3
"""Quick, evidence-based audit of a small-business website. Python 3.9+, no installs.

Prints findings you can verify and quote in a pitch. It never guesses: every finding
comes from the page's own HTML or headers.

Examples:
  python3 site_audit.py https://example-dental.com
  python3 site_audit.py example-dental.com --psi          # adds Google PageSpeed (mobile) numbers
  python3 site_audit.py https://a.com https://b.com --json > audits.json
"""
import argparse, json, re, ssl, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import date
from html.parser import HTMLParser

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"

BOOKING = {
    "Calendly": "calendly.com", "Acuity": "acuityscheduling", "Square Appointments": "squareup.com/appointments",
    "Setmore": "setmore.com", "SimplyBook": "simplybook", "Fresha": "fresha.com", "Booksy": "booksy.com",
    "Vagaro": "vagaro.com", "Mindbody": "mindbody", "Zocdoc": "zocdoc.com", "Practo": "practo.com",
    "Housecall Pro": "housecallpro", "Jobber": "getjobber", "ServiceTitan": "servicetitan", "OpenTable": "opentable",
    "Resy": "resy.com", "Booking widget (generic)": "book-online", "Cal.com": "cal.com/", "Google booking": "reserve with google",
    "Zoho Bookings": "zohobookings", "Picktime": "picktime.com", "Glofox": "glofox", "Wix Bookings": "wixbookings",
}
BUILDERS = {"Wix": "wix.com", "Squarespace": "squarespace", "WordPress": "wp-content", "GoDaddy builder": "godaddysites",
            "Weebly": "weebly", "Webflow": "webflow", "Shopify": "cdn.shopify", "Google Sites": "sites.google",
            "Jimdo": "jimdo", "Duda": "dudaone", "Hostinger builder": "zyrosite"}
PARKED = ["domain is for sale", "buy this domain", "parked free", "this domain may be for sale", "under construction",
          "coming soon", "website is under maintenance", "account has been suspended", "default web site page"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self._in_title = False; self.meta = {}; self.links = []; self.forms = 0
        self.inputs = 0; self.imgs = 0; self.imgs_no_alt = 0; self.scripts = []; self.iframes = []
        self.h1 = 0; self.jsonld = []; self._in_ld = False; self.text = []; self.icon = False; self.canonical = ""

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title": self._in_title = True
        elif tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k: self.meta[k] = a.get("content", "")
        elif tag == "a" and a.get("href"): self.links.append(a["href"])
        elif tag == "form": self.forms += 1
        elif tag in ("input", "textarea", "select"): self.inputs += 1
        elif tag == "img":
            self.imgs += 1
            if not a.get("alt"): self.imgs_no_alt += 1
        elif tag == "script":
            if a.get("src"): self.scripts.append(a["src"])
            if "ld+json" in a.get("type", ""): self._in_ld = True; self.jsonld.append("")
        elif tag == "iframe" and a.get("src"): self.iframes.append(a["src"])
        elif tag == "h1": self.h1 += 1
        elif tag == "link":
            rel = a.get("rel", "").lower()
            if "icon" in rel: self.icon = True
            if "canonical" in rel: self.canonical = a.get("href", "")

    def handle_endtag(self, tag):
        if tag == "title": self._in_title = False
        if tag == "script": self._in_ld = False

    def handle_data(self, d):
        if self._in_title: self.title += d
        elif self._in_ld: self.jsonld[-1] += d
        else: self.text.append(d)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
    t = time.time()
    with urllib.request.urlopen(req, timeout=25, context=ssl.create_default_context()) as r:
        body = r.read(4_000_000)
        return r.geturl(), r.status, dict(r.headers), body, time.time() - t


def psi(url, key=None):
    q = {"url": url, "strategy": "mobile", "category": "performance"}
    if key: q["key"] = key
    u = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?" + urllib.parse.urlencode(q)
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=120) as r:
        d = json.loads(r.read())
    lr = d["lighthouseResult"]; au = lr["audits"]
    return {"score": round(lr["categories"]["performance"]["score"] * 100),
            "lcp_s": round(au["largest-contentful-paint"]["numericValue"] / 1000, 1),
            "cls": round(au["cumulative-layout-shift"]["numericValue"], 3),
            "tbt_ms": round(au["total-blocking-time"]["numericValue"]),
            "weight_kb": round(au["total-byte-weight"]["numericValue"] / 1024)}


def audit(raw, use_psi=False, key=None, whatsapp=True):
    url = raw if re.match(r"https?://", raw) else "https://" + raw
    out = {"url": url, "issues": [], "good": [], "facts": {}}
    issue, good, F = out["issues"].append, out["good"].append, out["facts"]
    try:
        final, status, headers, body, secs = fetch(url)
    except ssl.SSLError as e:
        issue(f"HTTPS is broken ({e.__class__.__name__}): browsers show a 'Not secure' warning.")
        try:
            final, status, headers, body, secs = fetch("http://" + url.split("://", 1)[1])
        except Exception as e2:
            out["error"] = f"site did not load: {e2}"; return out
    except urllib.error.HTTPError as e:
        out["error"] = f"site returned HTTP {e.code}"; issue(f"The site returns an error page (HTTP {e.code})."); return out
    except Exception as e:
        out["error"] = f"site did not load: {e}"; issue("The website does not load at all."); return out

    html = body.decode(headers.get("Content-Type", "").split("charset=")[-1] if "charset=" in headers.get("Content-Type", "") else "utf-8", "replace")
    low = html.lower()
    p = Page()
    try: p.feed(html)
    except Exception: pass
    text = re.sub(r"\s+", " ", " ".join(p.text)).strip()
    F.update(final_url=final, status=status, html_kb=round(len(body) / 1024), server_seconds=round(secs, 2),
             title=p.title.strip()[:120], words=len(text.split()))

    if not final.startswith("https://"): issue("No HTTPS: the page loads over plain http, so browsers mark it 'Not secure'.")
    else: good("HTTPS works.")
    if any(s in low for s in PARKED) and F["words"] < 400:
        issue("The page looks parked, suspended or 'coming soon', so visitors see no real business site.")
    vp = "viewport" in p.meta
    if not vp: issue("No mobile viewport tag: on phones the page shows zoomed-out desktop layout.")
    else: good("Has a mobile viewport tag.")
    if not p.title.strip(): issue("The page has no title, which hurts Google results and the browser tab.")
    elif len(p.title.strip()) < 15: issue(f"The page title is very short (\"{p.title.strip()}\"), so Google has little to show.")
    if not p.meta.get("description"): issue("No meta description: Google picks random text for the search snippet.")
    if p.h1 == 0: issue("No main heading (h1) on the home page.")
    tel = [l for l in p.links if l.lower().startswith("tel:")]
    wa = [l for l in p.links if re.search(r"wa\.me/|api\.whatsapp\.com|whatsapp://", l, re.I)]
    mail = [l for l in p.links if l.lower().startswith("mailto:")]
    F.update(tap_to_call=bool(tel), whatsapp=bool(wa), email_link=bool(mail), forms=p.forms)
    if not tel: issue("No tap-to-call link: phone visitors can't call with one tap.")
    else: good("Has a tap-to-call link.")
    if wa: good("Has a WhatsApp link.")
    elif whatsapp: issue("No WhatsApp chat link, where most local customers would rather message than call.")
    if p.forms == 0 and not mail: issue("No contact form or email link on the home page.")
    blob = low + " ".join(p.scripts + p.iframes + p.links).lower()
    booking = [n for n, s in BOOKING.items() if s in blob]
    F["booking"] = booking
    if booking: good("Online booking: " + ", ".join(booking) + ".")
    elif not re.search(r"\bbook (an |your )?(appointment|online|now)|\bschedule (an |your )?(appointment|visit)", low):
        issue("No online booking: customers can't book or request a slot from the site.")
    maps = any("google.com/maps" in s or "maps.google" in s for s in p.iframes) or "maps.app.goo.gl" in blob or "google.com/maps" in blob
    F["map"] = maps
    if not maps: issue("No Google Maps embed or directions link.")
    builder = [n for n, s in BUILDERS.items() if s in blob]
    F["builder"] = builder
    years = [int(y) for y in re.findall(r"(?:©|&copy;|copyright)\s*(?:\d{4}\s*[-–]\s*)?(20\d{2})", low)]
    if years:
        F["copyright_year"] = max(years)
        if max(years) <= date.today().year - 2:
            issue(f"The footer still says © {max(years)}, which makes the site look unmaintained.")
    if not p.jsonld or not any("localbusiness" in j.lower() or "dentist" in j.lower() or "organization" in j.lower() for j in p.jsonld):
        issue("No LocalBusiness structured data, which helps Google show hours, address and reviews.")
    if not p.meta.get("og:image"): issue("No share image (og:image): links shared on WhatsApp or Facebook show no preview.")
    if p.imgs and p.imgs_no_alt / p.imgs > 0.5: issue(f"{p.imgs_no_alt} of {p.imgs} images have no alt text.")
    if F["html_kb"] > 1500: issue(f"The HTML alone is {F['html_kb']} KB, which is heavy for phones.")
    if secs > 2.5: issue(f"The server took {secs:.1f} s to send the page (measured from where this ran).")
    if "noindex" in p.meta.get("robots", "").lower(): issue("The page tells Google not to index it (robots noindex).")
    if F["words"] < 120: issue(f"Very little text on the home page ({F['words']} words), so Google has little to rank.")

    if use_psi:
        try:
            s = psi(final, key); F["pagespeed_mobile"] = s
            if s["lcp_s"] > 2.5: issue(f"On a phone the main content takes {s['lcp_s']} s to appear (Google PageSpeed, mobile). Good is under 2.5 s.")
            if s["cls"] > 0.1: issue(f"The layout jumps while loading (CLS {s['cls']}; good is under 0.1).")
            if s["score"] < 50: issue(f"Google PageSpeed mobile score is {s['score']}/100.")
            elif s["score"] >= 90: good(f"PageSpeed mobile score {s['score']}/100.")
        except Exception as e:
            F["pagespeed_mobile"] = f"unavailable: {e}"
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--psi", action="store_true", help="also fetch Google PageSpeed Insights (mobile)")
    ap.add_argument("--psi-key", help="optional PageSpeed API key for higher limits")
    ap.add_argument("--no-whatsapp", action="store_true", help="don't flag a missing WhatsApp link (US/Canada)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    res = [audit(u, a.psi, a.psi_key, not a.no_whatsapp) for u in a.urls]
    if a.json:
        print(json.dumps(res if len(res) > 1 else res[0], indent=2)); return
    for r in res:
        print(f"\n== {r['url']}")
        if r.get("error"): print("  error:", r["error"])
        f = r["facts"]
        if f: print(f"  title: {f.get('title') or '(none)'} | builder: {', '.join(f.get('builder') or []) or 'unknown'} | {f.get('words')} words")
        for i in r["issues"]: print("  ✗", i)
        for g in r["good"]: print("  ✓", g)


if __name__ == "__main__":
    main()
