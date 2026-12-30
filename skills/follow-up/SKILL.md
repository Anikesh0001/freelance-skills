---
name: follow-up
description: "Write follow-ups for businesses that haven't replied, and decide when to stop. Use when the user says 'follow up', 'they didn't reply', 'what's due today', 'second message', or when track-leads shows follow-ups due. At most two follow-ups, three days apart, each adding something new. The user sends them personally."
metadata:
  version: 1.0.0
---

# Follow up

Most replies come from the second or third touch, but a fourth message turns you into spam. The rule: **at most two follow-ups, three or more days apart, and each one gives something new.**

## What's due

```bash
python3 skills/track-leads/scripts/pipeline.py today
```

Lists follow-ups due today, then fresh leads. Work the follow-ups first: they're warmer.

## Follow-up 1 (day 3 to 4): give something

Same thread, shorter than the first message. Add value instead of "just checking in":

- **One more specific insight:** "Also noticed your Google listing shows old opening hours."
- **A visual:** a screenshot of their site on a phone next to a quick mock-up of a better first screen.
- **Social proof:** "A physio clinic I built for last month now gets 3 to 4 WhatsApp bookings a week from their site."

> Hi Dr. Rao, a quick follow-up. I made a rough mock-up of how Smile Dental's homepage could look on a phone (attached). Happy to share the free 3-point review too if useful.

## Follow-up 2 (day 7 to 10): the easy out

Short, friendly, closes the loop. Giving them an easy "no" often produces a "yes, actually…":

> Hi Dr. Rao, I won't keep messaging. If a website or online booking becomes a priority later, I'm one message away. All the best with the clinic!

After this, **stop.** Mark it `lost` if no reply after another week. You can revisit in three to six months with a genuinely new reason (a new service, a seasonal angle), counted as a fresh first message.

## Log every touch

```bash
python3 skills/track-leads/scripts/pipeline.py sent "Smile Dental"            # counts the follow-up, sets the next date
python3 skills/track-leads/scripts/pipeline.py set "Smile Dental" lost
```

## When they reply

- **Interested or asking questions:** answer quickly (within hours) and suggest a 10-minute call or a voice-note walkthrough → `discovery-call`.
- **Objection** (price, "we have Instagram", "not now") → `handle-objections`.
- **"No", "stop", "not interested"** → thank them in one line or say nothing, run `pipeline.py set "<business>" opted_out`, and never contact them again.

## Don'ts

- No guilt ("I've messaged three times…"), no fake deadlines ("only two slots left") unless literally true.
- Don't switch channel to chase (WhatsApp ignored, so call, then email, then DM). Pick one channel per lead. A walk-in after an ignored message is fine if you're nearby anyway.
- Never message outside business hours, or on their weekly holiday.
