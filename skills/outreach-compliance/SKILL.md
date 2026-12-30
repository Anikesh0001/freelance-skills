---
name: outreach-compliance
description: "Keep freelancer outreach to businesses legal and respectful: opt-outs, cold email rules (CAN-SPAM, GDPR/PECR, CASL, Australia Spam Act), India rules (DPDP Act, TRAI/DND for calls and SMS), WhatsApp Business policy, platform limits, and handling contact data. Use when the user asks 'is this legal', 'can I cold email/WhatsApp businesses in <country>', 'do I need an unsubscribe line', or before starting outreach in a new country. Practical guidance, not legal advice."
metadata:
  version: 1.0.0
---

# Outreach compliance

Respectful outreach is also the kind that works. This is a practical summary for one-to-one outreach to **businesses**, not legal advice. Rules change; check the official source for your country before scaling up.

## Rules that apply everywhere

1. **One-to-one, personal messages only.** No bulk blasts, no automation tools that send on your behalf, no purchased lists.
2. **Business contact details only:** numbers and emails the business published (signboard, Maps listing, website). Never personal numbers or emails found elsewhere, and never scrape personal social profiles.
3. **Say who you are:** real name, and how to reach or verify you.
4. **Honour opt-outs immediately and permanently**, on every channel. Keep a do-not-contact list (`pipeline.py set "<business>" opted_out`).
5. **No deception:** no fake "re:" subjects, no pretending you've worked together, no invented urgency, no false claims about their site.
6. **Protect the data:** lead lists and trackers stay private, out of git and public places, and are deleted when no longer needed.

## Country notes (cold email to businesses)

- **United States (CAN-SPAM):** allowed without prior consent. Needs an accurate "From" and subject, your physical postal address, a clear way to opt out, and opt-outs honoured within 10 business days. (FTC: "CAN-SPAM Act: A Compliance Guide for Business".)
- **UK (PECR + UK GDPR):** emailing corporate addresses (limited companies, LLPs) is generally allowed with an opt-out. Sole traders and partnerships are treated like individuals and need consent. Under GDPR you also need a legitimate-interest reason and must tell people where you got their details if they ask. (ICO guidance on electronic marketing.)
- **EU:** varies by country. Germany and Austria are strict (consent usually required even for businesses); others allow B2B email with legitimate interest. Check the national regulator.
- **Canada (CASL):** strict. You may email a business address that is conspicuously published, if the message is relevant to the recipient's role and the address isn't marked "no unsolicited email". Identify yourself and include an unsubscribe that works for 60 days.
- **Australia (Spam Act):** needs consent, but "inferred consent" can apply to conspicuously published business addresses when the message relates to their business. Identify yourself and include an unsubscribe.
- **India:** no specific cold-email law. The **DPDP Act 2023** governs personal data: business contact details are lower risk, but collect only what you need and delete on request. **Calls and SMS:** commercial calls and SMS fall under TRAI's rules (DND registry). Avoid unregistered promotional calling; one-to-one messages to a published business number are the common practice.

## WhatsApp

- WhatsApp's Business and Commerce policies expect people to have agreed to hear from you, and users can block and report. Personal, relevant, one-to-one messages to a number the business published for customers are common practice in many markets, but **mass messaging gets accounts banned**.
- Never use unofficial bulk-sender tools. Don't add businesses to groups. Stop at the first "no".

## Platforms

- **LinkedIn, Instagram, Facebook:** follow each platform's limits on connection requests and DMs. No automation extensions. Personalise every note.
- **Google Maps:** reading listings is fine; bulk scraping breaks Google's terms. Collect by hand or use open data (OpenStreetMap).

## Pre-flight checklist for a new market

- [ ] I know whether this country requires consent for B2B cold email.
- [ ] My messages include my name, a way to verify me, and an opt-out line (and a postal address for US email).
- [ ] I only use business-published contact details.
- [ ] I have a do-not-contact list and check it before every message.
- [ ] My lead files are private and out of version control.
