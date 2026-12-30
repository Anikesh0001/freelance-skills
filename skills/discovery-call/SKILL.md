---
name: discovery-call
description: "Prepare and run a short discovery call (or voice-note exchange) with an interested local business: agenda, questions, what to listen for, how to close for a proposal. Use when a lead replies with interest, says 'call me', 'tell me more', or the user asks 'what do I ask on the call'. Ends with clear scope inputs for write-proposal."
metadata:
  version: 1.0.0
---

# Discovery call

Ten to fifteen minutes. You talk 30%, they talk 70%. The goal is to understand what a website must do for *this* business, and to leave with agreement to send a proposal.

## Before the call (2 minutes)

From the tracker and audit, prepare:
- The three audit issues and the one that matters most to them.
- One similar example from your portfolio (or a competitor's site) to show.
- The package you expect to recommend, and its price, from `.agents/freelancer-profile.md`.

## Agenda

1. **Open (1 min):** thank them; "I'll ask a few questions about how customers find and book you, then suggest what would help. Sound okay?"
2. **Their business (4 to 5 min):**
   - How do new customers find you today? Roughly how many a week?
   - How do they book or enquire: phone, WhatsApp, walk-in, Instagram DMs?
   - What's annoying about that? (missed calls, back-and-forth on WhatsApp, no-shows)
   - Which services make you the most money, or do you want more of?
   - Who are your main competitors nearby? Do you like any of their websites?
3. **Their goal (2 min):** "If the website worked perfectly, what would be different in three months?" Write their words down. They go in the proposal.
4. **Practicalities (2 min):** existing domain or hosting or logins? Who will provide photos, logo, text? Any deadline (opening, season, festival)? Who else decides?
5. **Recommend (2 to 3 min):** one package, why it fits what they said, the price, the timeline, and 50% advance / 50% before go-live. Show the example.
6. **Close (1 min):** "Shall I send a one-page proposal today with exactly what's included?" Agree when they'll look at it.

## Listen for

- **Pain in their words** ("I miss calls when I'm with a patient") is the headline of your proposal.
- **Budget signals:** if they flinch at the price, offer the smaller package, not a discount.
- **Decision maker:** if a partner or spouse decides, offer to send the proposal to both, or a 5-minute call with them.
- **Red flags:** wants everything for a starter price, wants work before any advance, vague "make it like Amazon". Scope tightly or walk away politely.

## Voice-note version (common on WhatsApp)

If they prefer messages: send three short questions at a time, not all at once:
1. How do customers book you now? 2. What services do you most want more of? 3. Do you have a logo and photos we can use?

## After the call

- Within a few hours: send a summary plus the proposal (`write-proposal`).
- Update the tracker: `pipeline.py set "<business>" call_booked --note "wants booking for cleaning + whitening; deadline 15 Jan"`, then `proposal_sent` once sent.
