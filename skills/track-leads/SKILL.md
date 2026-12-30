---
name: track-leads
description: "Keep a simple CSV pipeline of local-business leads: add and import leads, log messages sent, see follow-ups due today, update statuses and see reply and win rates. Use when the user says 'what's due today', 'log that I messaged X', 'update the tracker', 'how is outreach going', 'pipeline', or at the start of any outreach session. Includes a no-install Python script."
metadata:
  version: 1.0.0
---

# Track leads

A pipeline you actually keep up to date beats a fancy CRM you abandon. One CSV, one script, a five-minute daily loop.

## The file

`leads/tracker.csv`, one row per business:
`business, city, trade, website, phone, email, contact_name, issues, channel, status, first_contact, last_contact, next_followup, followups, value, notes`

**Keep `leads/` in `.gitignore`.** It holds other people's contact details. Never commit, publish or paste it anywhere public.

Statuses: `new → audited → drafted → sent → replied → call_booked → proposal_sent → won` (or `lost` / `opted_out`).

## Commands

```bash
S=skills/track-leads/scripts/pipeline.py
python3 $S init
python3 $S import osm-leads.csv                      # from find-local-leads
python3 $S add "Smile Dental" --city Mysuru --trade dentist --phone "+91 ..." --issues "no site, 140 reviews"
python3 $S sent "Smile Dental" --channel whatsapp    # first message; next follow-up in 3 days
python3 $S sent "Smile Dental"                       # a follow-up; stops scheduling after 2
python3 $S set "Smile Dental" replied --note "asked price"
python3 $S set "Smile Dental" won                    # then edit 'value' with the amount
python3 $S today                                     # what to do now
python3 $S stats                                     # funnel, reply rate, revenue
```

## The daily loop (20 to 40 minutes)

1. `today`: send the follow-ups due first (`follow-up` skill drafts them).
2. Answer any replies within hours (`handle-objections`, `discovery-call`).
3. If fewer than 10 fresh leads remain, top up (`find-local-leads`).
4. Audit and draft 5 to 10 new first messages (`audit-prospect-site`, `write-first-message`). The user sends them.
5. Log every send with `sent`. Every reply gets a `set`.

Consistency matters more than volume: 5 to 10 personal messages a day, every working day, beats 200 in one burst.

## Reading the numbers

- **Reply rate under 10%:** the first message is too generic or the targeting is off. Make the observation more specific, or switch trade or area.
- **Replies but no calls:** the reply handling is slow or too salesy. Answer faster, and ask one easy question.
- **Calls but no wins:** the scope or price is unclear, or you're talking to the wrong person. Tighten the proposal; confirm who decides.
- Typical honest numbers for personal local outreach: 10 to 25% replies, and 1 win per 30 to 60 messages. Use them to plan how many messages you need for your monthly goal.

## Opt-outs

`set "<business>" opted_out` the moment anyone says no or stop. Never contact them again on any channel, and keep the row so you don't re-import them later.
