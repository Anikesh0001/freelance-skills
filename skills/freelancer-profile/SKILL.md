---
name: freelancer-profile
description: "Set up or update the freelancer's profile: what they sell, to whom, where, at what price, their proof and their rules. Every other skill in this pack reads it, so run this first. Use when the user says 'set up my profile', 'I'm a freelancer', 'here's what I offer', changes prices or niche, or when another skill finds no profile. Writes .agents/freelancer-profile.md."
metadata:
  version: 1.0.0
---

# Freelancer profile

One short file that every other skill reads, so you never re-explain who you are. It lives at `.agents/freelancer-profile.md` in the user's project. (Also check `.claude/freelancer-profile.md` and `freelancer-profile.md` in the project root, in that order.)

## If a profile exists

Read it, show a three-line summary, and ask only what changed. Edit in place. Keep it under about 60 lines: it gets read on every task.

## If not, interview briefly

Ask in one message, accept partial answers, and fill sensible defaults the user can correct. Don't block on anything except the offer and the market.

1. **Offer.** What do you build? (e.g. "fast mobile websites with online booking for clinics and salons")
2. **Market.** Which cities or countries, and which trades? Local works best: one city, two or three trades.
3. **Packages and prices** in local currency. If they have none, hand off to `price-website-projects`.
4. **Proof.** Portfolio link, two or three past sites, any testimonial. If there's none yet, note it: the pitch then leans on a free audit and a demo instead of case studies.
5. **Channels you will personally use:** WhatsApp, SMS, phone, email, Instagram DM, LinkedIn, walk-ins. Note what is normal in that market (WhatsApp in India, LatAm, much of Europe and Africa; email and phone in the US).
6. **Languages and tone.** e.g. English, or Hinglish for small businesses in North India; formal or friendly.
7. **Capacity and terms:** projects a month, delivery time, advance percentage (50% is standard).
8. **Hard rules:** things you never do (calling after 8 pm, messaging on weekends, certain industries).

## Write the file

```markdown
# Freelancer profile
_Last updated: YYYY-MM-DD_

## Offer
One sentence: who you help, what you build, the result.

## Market
- Cities/regions:
- Trades (priority order):
- Skip: chains, franchises, businesses with a recent professional site

## Packages
| Package | Price | Includes | Delivery |
|---|---|---|---|
| Starter | | | |
| Booking | | | |
| Care plan (monthly) | | | |

## Proof
- Portfolio:
- Best examples:
- Testimonials:

## Channels and voice
- Channels I send from:
- Language/tone:
- Signature / how I introduce myself:

## Terms
- Advance: 50% before build, 50% before go-live
- Capacity:

## Rules
- I send every message myself. No bulk tools, no automation sending on my behalf.
- Opt-outs are final.
- (user's own rules)
```

## Principles to keep in the profile

- **The user sends every message.** These skills draft, research and track. They never send, call or message anyone. Say so in the profile so every later task respects it.
- **Honesty is a selling point.** Real prices, real issues and real availability. No invented clients, no fake urgency, no claiming to be an agency if it's one person.
- **Keep lead data private.** Trackers and lead CSVs hold other people's contact details: keep them out of git and out of anything public.

## Related skills

Next: `find-local-leads` to build a list, then `audit-prospect-site` and `write-first-message`.
