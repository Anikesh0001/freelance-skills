---
name: deliver-website
description: "Build, test, deploy and hand over a small-business website after intake: design direction, mobile-first build, a two-axis QA gate (matches scope, works well), deploy to free static hosting, final payment, handover message. Use when the user says 'build the site for <client>', 'deliver', 'ready to launch', 'QA this site', or after client-intake. The money is earned here."
metadata:
  version: 1.0.0
---

# Deliver the website

A site that's fast, correct and clearly made for *this* business is what gets you referrals. Follow the steps in order; don't skip the QA gate.

## 1. Design direction (before any markup)

Write one line: the business, its customer, and the feeling the site must give. A dentist (calm, clean, trust) must not look like a gym (energy, contrast) or a law office (authority, restraint). Then make three choices: palette, type, layout. Details and the anti-template checklist: `references/design-direction.md`.

## 2. Build

- **Mobile first.** Design at 390 px wide, then enhance upwards. Most of their customers are on a phone on mobile data.
- **The main action in the first screen:** Call, WhatsApp or Book, big and obvious.
- **Real content only.** Client photos and text, never lorem ipsum in anything the client sees.
- **Ship exactly what the scope promises:** WhatsApp link (`https://wa.me/<countrycode><number>`), tap-to-call (`tel:`), Google Maps embed, a form that really delivers (Formspree, Netlify Forms, Web3Forms or email), booking if included, title, description, share image, LocalBusiness structured data, sitemap.
- **Fast by default:** compressed images (WebP or AVIF, sized for the screen), lazy-loading below the fold, no heavy framework for a brochure site. Plain HTML and CSS, or a static site generator, is usually right.
- Keep the build in `clients/<slug>/site/` (gitignored with the rest of `clients/`).

## 3. QA gate: both axes must pass

**Spec axis:** walk `clients/<slug>/scope.md` line by line. Every page, every feature, correct name, phone, address and hours. Nothing promised missing; nothing unpromised quietly added.

**Quality axis:** clean at 390 px, LCP under 2.5 s on mobile, form submitted end to end and received, every link, map and WhatsApp number tested, no console errors, HTTPS, SEO tags present, and it looks intentional.

Full checklist: `references/qa-checklist.md`. You can also run the pack's audit script against your own build: `python3 skills/audit-prospect-site/scripts/site_audit.py <preview-url> --psi`. It should come back with almost no issues.

Don't hand over with a known defect. For a stubborn bug: reproduce it exactly, isolate the cause, fix, re-verify.

## 4. Preview, then go live

1. Deploy a **preview** on a free subdomain (Cloudflare Pages, Netlify, Vercel or GitHub Pages) and send the link for review. Allow the rounds of changes in the scope (usually two).
2. After approval, **collect the final payment**, then connect their domain, force HTTPS, and set up redirects (www and non-www).
3. If SEO is in scope: submit the sitemap in Google Search Console, and update the Google Business Profile's website link.

## 5. Handover

Draft this for the user to send:

> Your website is live: https://smiledental.in 🎉
> What's included: <pages and features from the scope>
> How to ask for changes: message me here. Small edits are free for the next 2 weeks.
> Everything is in your name: domain at <registrar>, hosting at <host>.
> Optional: I offer a care plan at <price>/month for updates, edits and monthly checks.

Record in `clients/<slug>/handover.md`: live URL, hosting and registrar, payment dates and amounts, QA screenshots and the speed numbers.

Then: `pipeline.py set "<business>" won` and fill in `value`. Two weeks later, ask for a testimonial and a referral (`testimonials-and-referrals`).

## Rules

- The user talks to the client and collects payment. Draft messages; never send them yourself.
- Client files, logins and content stay local and out of git.
- Ownership transfers only after full payment, and the domain is always in the client's name.
