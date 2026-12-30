---
name: client-intake
description: "Collect everything needed to build a client's website after they say yes: written scope approval, advance payment, logo, photos, services and prices, hours, domain access, booking preferences. Use when the user says 'client said yes', 'what do I need from them', 'send the checklist', or before deliver-website. Produces a client-friendly checklist message and a local folder structure."
metadata:
  version: 1.0.0
---

# Client intake

Most delays come from missing content, not from building. Collect it all up front, in one friendly message, before you start.

## Before anything else

1. **Written scope approval.** The proposal (or its WhatsApp version), plus "yes" from the client in writing. Save it.
2. **Advance received** (usually 50%). No advance, no build: say it kindly and stick to it.

## The checklist message

Send as one message, grouped, with "send what you have, I'll help with the rest":

> Thanks for choosing me for Smile Dental's website! To start, please send:
>
> **Brand**: logo (any format, even a photo of the board), preferred colours if any
> **Photos**: 8 to 15: clinic front, reception, treatment room, team, and doctor's photo
> **Content**: list of services (with prices if you want them shown), opening hours, address, phone/WhatsApp number for the site
> **About**: 3 to 4 lines about the clinic and doctor (qualifications, years of experience)
> **Reviews**: okay to show your Google reviews on the site?
> **Domain**: do you already own a website address? If yes, who is it with? If not, I'll help you buy one in your name.
> **Booking**: which services can be booked online, and how long each appointment is
>
> Send what you have. I can write the text and suggest photos for anything missing.

Adapt the list to the trade: menus and food photos for restaurants, before/after photos for salons and gyms, licence numbers for trades that need them, practice areas for lawyers.

## Fill the gaps yourself (and say so)

- **No text:** draft it from the call notes and their Google listing; they approve it.
- **No photos:** suggest a 30-minute phone photo session (good light, tidy space), or clearly-licensed stock photos they approve. Never use their competitors' photos or random images from Google.
- **No logo:** a clean text logo in their colours, or quote logo design as an add-on.

## Accounts and access

- Domain and any paid tools (booking, email) are **in the client's name**, paid by the client. You get access as a collaborator, never ownership.
- Ask for access in a secure way: they add you as a user, or share a login by phone or a password manager, not in a public group chat. Never ask for their bank or email passwords.

## Keep it organised locally

```
clients/<client-slug>/
  scope.md      # the approved proposal
  intake/       # logo, photos, texts, logins (never commit this)
  site/         # the build
  handover.md   # live URL, hosting, payments log
```

Add `clients/` to `.gitignore`. Client files and logins never go into a public repo.

## Then

When the essentials are in (logo or name, a few photos, services, contact details), start `deliver-website`. Don't wait for perfect content: build with what you have and drop in the rest later.
