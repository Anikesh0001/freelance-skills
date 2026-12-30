---
name: audit-prospect-site
description: "Audit a prospect's website and turn it into three specific, verifiable problems with plain-language fixes, ready to quote in a pitch or a free audit. Use when the user shares a business URL, says 'audit this site', 'what's wrong with their website', 'free audit', or before writing a pitch to a business that has a site. Includes a no-install Python audit script with optional Google PageSpeed data."
metadata:
  version: 1.0.0
---

# Audit a prospect's site

A pitch that names a real problem gets replies. A pitch with an invented one gets blocked. Every issue you report must be something the owner can check on their own phone in ten seconds.

## 1. Run the script

```bash
python3 skills/audit-prospect-site/scripts/site_audit.py https://their-site.com
python3 skills/audit-prospect-site/scripts/site_audit.py their-site.com --psi --psi-key YOUR_KEY   # adds mobile speed
python3 skills/audit-prospect-site/scripts/site_audit.py their-site.com --no-whatsapp            # US/Canada
```

It checks HTTPS, the mobile viewport, title and description, h1, tap-to-call, WhatsApp, contact form, online booking (Calendly, Fresha, Practo, Zocdoc, Square and about 20 more), Google Maps, copyright year, structured data, the share image, alt text, page weight, noindex and parked or "coming soon" pages. It also reports the site builder (Wix, WordPress, Squarespace…).

`--psi` adds Google PageSpeed Insights numbers for mobile (score, LCP, CLS). Without a key Google often answers "429 Too Many Requests". A free key from Google Cloud console ("PageSpeed Insights API") fixes that.

## 2. Look with your own eyes (the script can't)

Open the site at phone size (390 px wide, or on an actual phone) and check:

- **First screen:** within three seconds, can you tell what they do, where, and how to contact them?
- **Contact path:** how many taps from landing to calling, WhatsApping or booking?
- **Trust:** real photos or stock? Prices or services listed? Reviews shown? Recent posts or news?
- **Broken bits:** dead links, a form that errors, a map pointing to the wrong place, text overflowing the screen.
- **Compare** with the best competitor in the same area. "Your competitor two streets away takes online bookings" is a strong line.

Screenshots of real problems are the best proof. Take them at phone size.

## 3. Choose the three issues

Rank everything found by **lost customers**, not by technical severity:

1. Things that stop contact: site down, no phone link, broken form, no booking where competitors have it.
2. Things that stop trust: "Not secure" warning, zoomed-out desktop layout on phones, © 2019, stock photos, parked page.
3. Things that stop discovery: no title or description, no LocalBusiness data, noindex, thin text.

Pick the top three. For each, write:

- **What I saw:** a fact, e.g. "On a phone, the site shows the desktop layout zoomed out."
- **Why it costs them:** one line, in customer terms: "Most of your visitors are on phones and will leave rather than pinch-zoom."
- **The fix:** plain words, no jargon: "A mobile layout with a big Call button at the top."

## Rules

- **Never report what you didn't verify.** If the script says "no booking" but there's a "Book now" button that goes to WhatsApp, that counts as booking.
- **Speed numbers depend on location.** Don't quote load times measured from another country as if they were the customer's experience. Use PageSpeed (it simulates a phone) or measure from the same region.
- **No insults.** The owner or their nephew may have built it. "Here are three quick wins" lands; "your site is terrible" doesn't.
- Don't send the full audit up front. One issue goes in the first message; the full three are the "free audit" you offer.

## Output

```
Business — site
1. <What I saw> → <why it matters> → <fix>
2. ...
3. ...
Strongest opener: <the one issue to lead the first message with>
```

Save the three issues to the tracker (`pipeline.py add ... --issues "..."` or edit the row), then go to `write-first-message`.
