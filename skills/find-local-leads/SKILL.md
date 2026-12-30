---
name: find-local-leads
description: "Build a list of local businesses that need a website or a better one: no site, a broken or outdated site, no booking, poor mobile experience. Use when the user says 'find leads', 'find clients', 'prospect', 'businesses near me without a website', names a city and trade, or wants more people to pitch. Includes a free OpenStreetMap script (no API key) and a manual Google Maps method. For checking a specific site, see audit-prospect-site."
metadata:
  version: 1.0.0
---

# Find local leads

Goal: 10 to 20 qualified, reachable businesses per session, not 500 scraped rows. One good lead you can reach beats ten you can't.

Read `.agents/freelancer-profile.md` first for the city, trades and what to skip. If it's missing, ask for the city and two or three trades, then suggest running `freelancer-profile`.

## Who buys websites (best first)

1. **No website, active business.** Has Google reviews, posts on Instagram or Facebook, takes bookings by phone. The pitch writes itself.
2. **Website is broken:** doesn't load, expired SSL, parked domain, "coming soon" for months.
3. **Website exists but loses customers:** not mobile-friendly, no tap-to-call, no booking, footer © from years ago, very slow on phones.
4. **Good site, weak spot:** fine, but no online booking or no WhatsApp. A smaller, easier sale.

Trades that buy: dentists and clinics, physios, salons and spas, gyms and yoga studios, tutors and coaching centres, restaurants and cafes, plumbers, electricians, HVAC, roofers, cleaners, lawyers, accountants, real-estate agents, photographers, wedding vendors.

**Skip:** chains and franchises (head office decides), businesses with a recent agency-built site, anything with no phone, email or social profile, and personal or residential numbers.

## Method A: OpenStreetMap script (free, fast, rough)

```bash
python3 skills/find-local-leads/scripts/osm_leads.py "Mysuru, India" --trades dentist,salon,gym
python3 skills/find-local-leads/scripts/osm_leads.py --list-trades
```

- Writes `osm-leads.csv` with name, trade, phone, email, social, address, a Google Maps search link and an OSM link. By default it keeps only businesses with **no website listed**; add `--all` to keep everyone.
- Filters out branded chains.
- OSM coverage varies. Big cities in Europe and North America are good; many Indian towns are thin. Treat every row as "probably", and confirm on Google Maps before contacting.
- Data © OpenStreetMap contributors (ODbL). Fine for your own prospecting; credit OSM if you publish anything derived from it.

## Method B: Google Maps by hand (best quality)

Search `"<trade> in <area>"` on Google Maps. For each listing, check in this order:

1. **Website button.** None means a tier-1 lead. If there is one, open it on your phone.
2. **Reviews:** at least 15 to 20 and recent ones mean a real, active business worth pitching.
3. **Phone** shown, and whether it's a mobile (WhatsApp-able) number.
4. **Photos and posts:** an owner who uploads photos cares about presentation.
5. **Instagram or Facebook** linked, or searchable by name: often how they take bookings today.

Record each one in the tracker as you go (see below). Work an area, not a whole city: one neighbourhood, one trade, 20 listings.

If you use a browser-automation tool, keep it to a handful of searches a day at human pace, and only collect what's on the public listing. Don't bulk-scrape Google Maps: it's against Google's terms and gets your IP blocked.

## Method C: walk and look (underrated)

Shops on your own street, clinics you pass, the gym you train at. Businesses you can visit convert far better than strangers. Note name, phone (from the board) and what's missing online.

## Qualify before you keep it

Score each lead 0 to 3 and keep 2s and 3s:

- +1 reachable: a business phone, WhatsApp, email or active DM
- +1 visible need: no site, broken site, or two or more clear issues
- +1 can pay: real premises, reviews, more than one staff member, a mid or premium area

Write the reason in one line: "No website, 140 reviews, books by phone only." That line becomes the opening of your pitch.

## Save to the tracker

```bash
python3 skills/track-leads/scripts/pipeline.py import osm-leads.csv
python3 skills/track-leads/scripts/pipeline.py add "Smile Dental" --city Mysuru --trade dentist --phone "+91 ..." --issues "no website, 140 reviews"
```

Keep `leads/` and every lead CSV out of git: they hold other people's contact details.

## Output to the user

A short table: business, trade, contact route, score, one-line reason. Then suggest the next step: `audit-prospect-site` for leads that have sites, `write-first-message` for no-website leads.
