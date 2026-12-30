# Contributing

Thanks for helping. The bar for this pack: everything should help a solo freelancer win honest local clients, and nothing should make spam easier.

## Good contributions

- Message examples that worked for you (with all names and numbers changed).
- New trades for `osm_leads.py`, or better booking-tool detection in `site_audit.py`.
- Compliance notes for your country, with a link to the official source.
- Clearer wording, fixed mistakes, translated examples.

## Won't be accepted

- Bulk sending, auto-messaging, scraping personal profiles, or anything that gets around platform limits.
- Real lead data, real client details or anyone's contact information.
- Claims that can't be backed up (invented stats or results).

## Skill format

Each skill is `skills/<name>/SKILL.md`, with frontmatter:

```yaml
---
name: <same as the folder name>
description: "What it does and when to use it, including the phrases that should trigger it. Under 1024 characters."
metadata:
  version: 1.0.0
---
```

Keep the body practical: steps, examples, rules. Long reference material goes in `skills/<name>/references/`. Scripts go in `skills/<name>/scripts/` and use only the Python standard library.

Run `python3 scripts/check.py` before opening a pull request.
