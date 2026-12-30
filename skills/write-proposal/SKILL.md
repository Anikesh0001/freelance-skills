---
name: write-proposal
description: "Write a one-page website proposal for a local business after a call or interested reply: their goal in their words, exact scope, what they provide, timeline, price and 50/50 payment terms. Use when the user says 'write a proposal', 'send a quote', 'they want the price in writing', or after discovery-call. Produces a short document or a WhatsApp-length version."
metadata:
  version: 1.0.0
---

# Write a proposal

One page. A small business owner should read it in two minutes on a phone and know exactly what they get, when, and for how much. Long proposals don't close faster; clear ones do.

Inputs: discovery-call notes (or the reply thread), audit issues, the package and prices in `.agents/freelancer-profile.md`.

## Structure

```markdown
# Website proposal for <Business>
Prepared by <Your name> · <date> · valid for 14 days

## What you told me
<1 to 3 lines in their words: "You miss calls during appointments and want patients to book cleanings online.">

## What I'll build
<Package name> — a fast, mobile-first website with:
- <page/section list, e.g. Home, Services with prices, About, Gallery, Contact>
- WhatsApp chat button and tap-to-call
- Online booking for <services> via <tool>
- Google Maps, opening hours, reviews section
- Basic SEO: titles, descriptions, Google Business Profile link, sitemap
- Hosting setup on <host>; connected to your domain <domain or "a new domain, ~₹800/yr, paid by you">

## Not included (available later)
- <e.g. online payments, blog, extra languages, logo design>

## What I need from you
- Logo, 8 to 15 photos (or I'll use a shoot / quality stock you approve)
- Services list with prices, opening hours
- Access to your domain (or we buy one in your name)

## Timeline
Day 0: advance received, content collected
Day 3: first version to review on a private link
Day 5: your changes (up to 2 rounds)
Day 6 to 7: live on your domain

## Investment
<Price> total
- 50% (<amount>) to start
- 50% (<amount>) after your approval, before it goes live on your domain
Optional care plan: <price>/month for edits, updates and uptime checks.

## Next step
Reply "yes" and I'll send payment details and a content checklist.
```

## Rules

- **Exact scope.** List pages and features. Anything not listed is "later, quoted separately". This prevents endless free extras.
- **Their words first.** The "What you told me" section is what makes it feel personal and gets a yes.
- **One price, one recommended package.** If they need a choice, two options at most (e.g. Starter vs Booking), with the recommended one marked.
- **Revisions capped** (usually two rounds) and **domain in the client's name**: it's theirs, and it builds trust.
- **No hidden costs.** Domain, paid booking tools and email hosting are listed with who pays.
- Currency and tax as local practice requires (e.g. mention GST if you're registered in India; otherwise don't).

## WhatsApp version

For owners who won't open a document, send five lines:
> Proposal for Smile Dental:
> • Mobile website (Home, Services+prices, About, Gallery, Contact) with WhatsApp, Maps and online booking for cleanings
> • Live in 7 days, 2 rounds of changes
> • ₹14,999: ₹7,500 to start, ₹7,499 before it goes live
> • You provide logo, photos, price list
> Shall I start?

## After sending

`pipeline.py set "<business>" proposal_sent`. If there's no reply in 3 days, one follow-up asking if they have questions. On yes: `client-intake`, then `deliver-website`.
