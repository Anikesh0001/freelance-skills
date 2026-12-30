# Freelance Skills

**Agent skills that help web freelancers land local-business clients: find them, audit their sites, write honest personal pitches, follow up, close and deliver.**

Works with Claude Code, Codex, Cursor and any agent that reads [Agent Skills](https://agentskills.io). 14 skills, 3 small Python scripts, no API keys, no paid tools.

[![MIT licence](https://img.shields.io/badge/licence-MIT-1f6feb)](LICENSE)
![14 skills](https://img.shields.io/badge/skills-14-e85d3a)
![No API keys](https://img.shields.io/badge/API%20keys-none-2e8b57)

<img src="docs/demo.gif" alt="The pack's scripts finding Austin businesses with no website, auditing a site and showing today's follow-ups" width="860">

What a session with your agent looks like (illustrative example):

```
You:    find dentists and salons in Mysuru without a website
Agent:  26 independent businesses with no website listed. Top 10 by reachability:
        Smile Dental · dentist · +91 9845… · 140 reviews, books by phone only …

You:    audit brightsmiles.com and write the first message
Agent:  1. On a phone the site shows the desktop layout zoomed out → patients leave
        2. No online booking, while 2 nearby practices have it
        3. Footer says © 2019 → looks unmaintained
        Draft (email, 64 words): "Hi Maria, I was looking at Bright Smiles' site on my phone…"

You:    what's due today?
Agent:  3 follow-ups due, 7 fresh leads ready. Follow-up #1 for Smile Dental: …
```

## Why this exists

Most "AI outreach" tools blast thousands of generic messages and burn your reputation. Local businesses (the clinic, the salon, the plumber down the road) still need websites, and they reply to people who clearly looked at *their* business.

These skills make your agent a careful assistant for that kind of outreach:

- **Real observations, not templates.** Every pitch starts from something verifiable about that business.
- **You stay in control.** The agent researches, drafts and tracks. **You send every message yourself.** Nothing is automated or sent on your behalf.
- **Honest by design.** Real prices, no invented clients, no fake urgency, opt-outs respected forever.
- **The whole job, not just the pitch:** pricing, calls, proposals, intake, delivery QA, referrals.

## Install

**npx skills** (Claude Code, Codex, Cursor and 20+ other agents):

```bash
npx skills add Anikesh0001/freelance-skills --all
npx skills add Anikesh0001/freelance-skills --skill find-local-leads audit-prospect-site
```

**Claude Code plugin:**

```
/plugin marketplace add Anikesh0001/freelance-skills
/plugin install freelance-skills
```

**Manual:** copy the folders in `skills/` into `.claude/skills/` (Claude Code) or `.agents/skills/` (other agents).

Then tell your agent: **"set up my freelancer profile"**.

## The skills

| Stage | Skill | What it does |
|---|---|---|
| Setup | [freelancer-profile](skills/freelancer-profile/SKILL.md) | Your offer, market, prices, proof and rules, saved once and read by every other skill |
| | [price-website-projects](skills/price-website-projects/SKILL.md) | Three-package pricing with ranges for India, US/UK/EU and more |
| Find | [find-local-leads](skills/find-local-leads/SKILL.md) | Free OpenStreetMap script plus a manual Google Maps method; qualifies leads 0 to 3 |
| | [audit-prospect-site](skills/audit-prospect-site/SKILL.md) | Script that checks 20+ things (HTTPS, mobile, booking, tap-to-call, SEO…) → three issues worth quoting |
| Pitch | [write-first-message](skills/write-first-message/SKILL.md) | WhatsApp, SMS, email, DM, LinkedIn and walk-in scripts built from one real observation |
| | [follow-up](skills/follow-up/SKILL.md) | At most two follow-ups that each add something new, then a graceful stop |
| | [handle-objections](skills/handle-objections/SKILL.md) | Honest answers to "too expensive", "we have Instagram", "my nephew does it"… |
| Close | [discovery-call](skills/discovery-call/SKILL.md) | A 10-minute call agenda, the questions to ask, and how to close for a proposal |
| | [write-proposal](skills/write-proposal/SKILL.md) | One-page proposal (and a 5-line WhatsApp version) with exact scope and 50/50 terms |
| Deliver | [client-intake](skills/client-intake/SKILL.md) | One checklist message to collect logo, photos, content and access |
| | [deliver-website](skills/deliver-website/SKILL.md) | Design direction, mobile-first build, two-axis QA gate, preview → live → handover |
| | [testimonials-and-referrals](skills/testimonials-and-referrals/SKILL.md) | Ask for reviews and introductions; write short, truthful case studies |
| Always | [track-leads](skills/track-leads/SKILL.md) | CSV pipeline: import, log sends, today's follow-ups, reply and win rates |
| | [outreach-compliance](skills/outreach-compliance/SKILL.md) | Opt-outs, CAN-SPAM, GDPR/PECR, CASL, India DPDP/TRAI, WhatsApp and platform rules |

## The scripts (Python 3.9+, standard library only)

```bash
# Businesses with no website, from OpenStreetMap (free, no key)
python3 skills/find-local-leads/scripts/osm_leads.py "Austin, Texas" --trades plumber,electrician

# Evidence-based audit of a site (add --psi for Google PageSpeed mobile numbers)
python3 skills/audit-prospect-site/scripts/site_audit.py brightsmiles.com

# Your pipeline
python3 skills/track-leads/scripts/pipeline.py today
```

## A day with these skills

1. `track-leads`: send the follow-ups due today.
2. Reply fast to anyone who answered: `handle-objections`, `discovery-call`, `write-proposal`.
3. `find-local-leads` → `audit-prospect-site` → `write-first-message` for 5 to 10 new businesses. You send them.
4. Log every send. Twenty to forty minutes a day, every working day.

## Privacy

Lead lists, trackers and client files contain other people's contact details. The included `.gitignore` keeps `leads/`, `clients/`, CSV files and your profile out of git. Keep it that way: never publish lead data.

## Contributing

New trades, better message examples from real experience, country-specific compliance notes and bug fixes are all welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT. OpenStreetMap data used by `osm_leads.py` is © OpenStreetMap contributors, available under the ODbL.

Not legal advice: `outreach-compliance` is a practical summary; check your country's official guidance.
