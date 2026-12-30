# Pre-delivery QA checklist

Run before the client sees anything as "done". Both axes must pass.

## Axis 1: matches the scope

Open `clients/<slug>/scope.md` and tick every line.

- [ ] Every page and section in the scope exists.
- [ ] Every promised feature works: WhatsApp link, tap-to-call, Maps, enquiry form, booking (if included), SEO tags.
- [ ] Real client content and photos everywhere; no placeholder text the client will see.
- [ ] Business name, phone, WhatsApp number, address and hours match the intake exactly. (A wrong phone number on a live site loses real customers.)
- [ ] Nothing promised is missing; nothing unpromised was added and billed.

## Axis 2: works well

**Mobile (most visitors)**
- [ ] At 390 px wide (or a real phone): nothing overflows, text is readable without zoom, buttons are easy to tap.
- [ ] The main action (Call / WhatsApp / Book) is visible in the first screen.

**Speed**
- [ ] Google PageSpeed (mobile): LCP under 2.5 s, CLS under 0.1. Check at pagespeed.web.dev or with the pack's `site_audit.py --psi`.
- [ ] Images compressed and sized for the screen; nothing over about 300 KB above the fold.

**Function**
- [ ] Every link works; none point to a staging URL.
- [ ] The WhatsApp link opens a chat with the right number; tap-to-call dials the right number.
- [ ] The form, submitted end to end, actually arrives in the client's inbox or WhatsApp. Test it yourself, then have the client confirm.
- [ ] Booking works through to confirmation, and the client receives the notification.
- [ ] Map shows the right location.
- [ ] No errors in the browser console.

**Polish and SEO**
- [ ] Title, meta description, share image (og:image), favicon.
- [ ] LocalBusiness structured data with name, address, phone and hours.
- [ ] Sitemap and robots.txt; no "noindex" left over from the preview.
- [ ] HTTPS on the live domain; no mixed-content warnings; www and non-www both redirect to one address.
- [ ] Looks intentional, not templated (see `design-direction.md`).
- [ ] Checked in at least two browsers (Chrome and Safari on iPhone if possible).

## Record it

Save a phone-size screenshot and the PageSpeed numbers in `clients/<slug>/handover.md`. Showing the client "loads in 1.2 s on a phone" justifies the price and the care plan.
