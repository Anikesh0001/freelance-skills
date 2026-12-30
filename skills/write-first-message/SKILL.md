---
name: write-first-message
description: "Write the first message to a local business, by WhatsApp, SMS, email, Instagram DM, LinkedIn or a walk-in script, personalised from a real observation about their business or website. Use when the user says 'write a pitch', 'message this business', 'cold message', 'what do I say to them', or after audit-prospect-site / find-local-leads. Drafts only: the user sends every message personally."
metadata:
  version: 1.0.0
---

# Write the first message

The only job of the first message is a reply. Not a sale, not a call booked: a reply.

Read `.agents/freelancer-profile.md` for the offer, prices, proof, channel and tone. Use the lead's one-line reason or audit issues from the tracker.

## The shape (every channel)

1. **Their name**, the business name or the owner's if known. Never "Dear Sir/Madam".
2. **One specific observation** that proves you looked: "I saw Smile Dental has 140 Google reviews but no website, so people searching 'dentist near Kuvempunagar' only find your competitors' sites."
3. **One line on what you do**, tied to that observation: "I build simple mobile websites for clinics with WhatsApp and online booking."
4. **Proof, if you have it:** one link (portfolio or a similar site). Only one link in a first message.
5. **A low-effort question:** "Would a free 3-point review of your online presence be useful?" or "Shall I send a quick mock-up of what it could look like?"

Leave out: prices, long feature lists, "we are a leading agency", attachments, several links, emojis in a first contact (one is fine on WhatsApp in casual markets).

## Channel rules

**WhatsApp / SMS (India, LatAm, Africa, much of Europe)**
- 45 to 70 words. Mirror the market's language: English, Hinglish, Hindi, Kannada, Spanish… If unsure, write English.
- Only message a number published for the business (Maps listing, signboard, website). Never a personal number found elsewhere.
- Business hours only. No voice notes or calls in the first contact.

**Email (US, UK, AU, B2B)**
- Subject: 3 to 6 words, specific, lower-case feel: "smile dental website", "booking on your site".
- Body: three or four short sentences, plain text, no images, one link.
- Add a simple opt-out line ("If this isn't useful, reply 'no' and I won't email again"), plus your name and a real way to identify you. See `outreach-compliance` for the legal minimum in each country.

**Instagram / Facebook DM**
- Shorter (30 to 50 words). Reference a specific post: "Loved the before/after you posted on Tuesday."
- Ask before sending any link: "Mind if I send a quick idea for your page?"

**LinkedIn**
- Connection note under 300 characters, no pitch, just the observation and a reason to connect. Pitch only after they accept.

**Walk-in**
- Ask for the owner or manager, and say it in 20 seconds: name, the observation, the free-audit offer. Leave a card or a printed one-page audit. Follow up on WhatsApp the same day: "Nice meeting you at the clinic today…"

## Examples

WhatsApp, no website:
> Hi Dr. Rao, I'm Arjun, a web designer in Mysuru. Smile Dental has 140 great Google reviews, but no website, so people searching online land on other clinics first. I build simple mobile sites for clinics with WhatsApp and appointment booking. Here's one I made: example.com. Would a free mock-up for Smile Dental be useful?

Email, weak site (US):
> Subject: booking on your site
>
> Hi Maria, I was looking at Bright Smiles' site on my phone. It shows the desktop layout zoomed out, and there's no way to book online, though two dentists nearby offer it. I build fast mobile sites with online booking for dental practices (example: example.com). Want me to send a free 3-point review of your site?
>
> Sam Lee, Austin TX · reply "no" and I won't follow up.

## Quality check before handing over

- Could this message be sent to any other business unchanged? Then it isn't personal enough: rewrite the observation.
- Is every claim true and checkable? No invented stats or clients.
- Under the word limit for the channel?
- Does it end with a question that can be answered with "yes"?

## Hand-off

Give the user the drafts and the exact number, email or profile to send to. **The user sends it.** Never send, schedule or automate it. After they send, log it: `python3 skills/track-leads/scripts/pipeline.py sent "<business>" --channel whatsapp`. The follow-up date is set automatically; see `follow-up`.
