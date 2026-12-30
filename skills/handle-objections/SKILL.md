---
name: handle-objections
description: "Reply to a local business's objection or hesitation about a website project: too expensive, 'we have Instagram', 'business comes by word of mouth', 'my nephew does it', 'not now', 'send details', 'what's the guarantee'. Use when the user pastes a prospect's reply or asks 'how do I answer this'. Honest, short replies that keep the conversation going without pressure."
metadata:
  version: 1.0.0
---

# Handle objections

An objection is a question in disguise. Acknowledge it, answer with one relevant fact or example, then ask one easy question. Three or four sentences, in the same channel and tone they used.

Read `.agents/freelancer-profile.md` for packages, prices and proof. Never invent results or clients.

## Common objections

**"Too expensive" / "What's the price?"**
Give the real price for the package that fits, with what it includes and the payment split. Then offer a smaller first step instead of discounting the same scope.
> The starter site is ₹7,999: a mobile site with WhatsApp, Google Maps and an enquiry form, live in about 5 days, half now and half when you're happy. If you'd rather start smaller, I can do a one-page site first and add booking later. Which sounds better?

Never drop the price just because they asked. Cut scope instead.

**"We already have Instagram / Facebook / Google listing"**
Agree. Then show the gap: search intent, booking, trust, and owning their presence.
> Instagram is great for showing your work. A website catches the people searching "salon near me" on Google, who never see your Instagram, and lets them book without waiting for a DM reply. I'd link both together. Want me to show you how a competitor nearby does it?

**"Business comes from word of mouth"**
> That's the best kind. When someone recommends you, the first thing their friend does is search your name. A simple site with reviews, prices and a Book button turns those recommendations into appointments instead of "I'll call later".

**"My nephew / a friend does it"**
Respect it and offer to help, not replace.
> Makes sense to keep it in the family. If useful, I can send my free 3-point review so they know what to fix first. No obligation.

**"Not now" / "After the season / festival"**
> No problem. When would be a better time, after Diwali or in January? I'll message you then. (Log the date and actually follow up then.)

**"Send details / send your portfolio"**
Send one link and one short paragraph, then ask a question so it doesn't die in their inbox.
> Here's my work: example.com. For a clinic like yours I'd suggest the Booking package (₹14,999): online appointments, WhatsApp and Google Maps. Should I make a quick free mock-up of your homepage so you can see it first?

**"What if it doesn't bring customers?"**
Be honest: a website is not a guarantee. Promise what you control.
> I can't promise customer numbers, and anyone who does is guessing. What I can promise: it loads fast on phones, shows up properly when people search your name, and makes booking one tap. I'll also set up your Google listing to point to it.

**"Can you do it cheaper / free first?"**
Offer a free mock-up or audit, never free full work. Payment terms: 50% advance before building, 50% before it goes live on their domain.

**"Who are you? Is this a scam?"**
Fair question. Give your full name, location, portfolio and offer a call or to meet in person. Never ask for payment before a call in that case.

## Rules

- One objection, one answer. Don't pre-empt five others.
- No pressure tactics, fake scarcity or fake discounts ("today only").
- If they say no twice, accept it gracefully. Log `lost` or `opted_out` in the tracker.
- When the answer lands and they're curious, move to `discovery-call` or `write-proposal`.
