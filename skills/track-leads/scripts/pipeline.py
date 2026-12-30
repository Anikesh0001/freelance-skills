#!/usr/bin/env python3
"""A plain-CSV lead pipeline: who to contact, who to follow up today, and how it's going.

The file is leads/tracker.csv by default (keep it out of git: it holds business contact data).

  python3 pipeline.py init
  python3 pipeline.py add "Smile Dental" --city Mysuru --trade dentist --phone "+91 98450 00000" --website smiledental.in
  python3 pipeline.py import osm-leads.csv            # bring in rows from find-local-leads
  python3 pipeline.py sent "Smile Dental"             # first message sent today, follow-up in 3 days
  python3 pipeline.py set "Smile Dental" replied --note "asked for price"
  python3 pipeline.py today                           # follow-ups due + fresh leads to work
  python3 pipeline.py stats
"""
import argparse, csv, os, sys
from datetime import date, timedelta

COLS = ["business", "city", "trade", "website", "phone", "email", "contact_name", "issues", "channel",
        "status", "first_contact", "last_contact", "next_followup", "followups", "value", "notes"]
STATUSES = ["new", "audited", "drafted", "sent", "replied", "call_booked", "proposal_sent", "won", "lost", "opted_out"]
CLOSED = {"won", "lost", "opted_out"}
GAP = 3          # days between touches
MAX_FOLLOWUPS = 2


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="") as f:
        return [{c: r.get(c, "") for c in COLS} for r in csv.DictReader(f)]


def save(path, rows):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)


def find(rows, name):
    hits = [r for r in rows if r["business"].lower() == name.lower()] or [r for r in rows if name.lower() in r["business"].lower()]
    if not hits: sys.exit(f"No lead matching '{name}'.")
    if len(hits) > 1: sys.exit("More than one match: " + "; ".join(r["business"] for r in hits))
    return hits[0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", default="leads/tracker.csv")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    a = sub.add_parser("add"); a.add_argument("business")
    for c in ["city", "trade", "website", "phone", "email", "contact_name", "issues", "channel", "notes", "value"]:
        a.add_argument("--" + c.replace("_", "-"), dest=c, default="")
    i = sub.add_parser("import"); i.add_argument("csv")
    s = sub.add_parser("sent"); s.add_argument("business"); s.add_argument("--channel", default="")
    st = sub.add_parser("set"); st.add_argument("business"); st.add_argument("status", choices=STATUSES); st.add_argument("--note", default="")
    sub.add_parser("today"); sub.add_parser("stats")
    o = ap.parse_args()
    rows, today = load(o.file), date.today()

    if o.cmd == "init":
        if rows: sys.exit(f"{o.file} already has {len(rows)} leads.")
        save(o.file, []); print(f"Created {o.file}. Add it to .gitignore: it will hold contact details."); return
    if o.cmd == "add":
        if any(r["business"].lower() == o.business.lower() for r in rows): sys.exit("Already in the tracker.")
        r = {c: getattr(o, c, "") for c in COLS}; r.update(business=o.business, status="new", followups="0")
        rows.append(r); save(o.file, rows); print("Added", o.business); return
    if o.cmd == "import":
        have = {r["business"].lower() for r in rows}; n = 0
        with open(o.csv, newline="") as f:
            for x in csv.DictReader(f):
                nm = (x.get("business") or x.get("name") or "").strip()
                if not nm or nm.lower() in have: continue
                r = {c: "" for c in COLS}
                r.update(business=nm, city=x.get("city", ""), trade=x.get("trade", ""), website=x.get("website", ""),
                         phone=x.get("phone", ""), email=x.get("email", ""), status="new", followups="0",
                         notes=" ".join(v for v in [x.get("address", ""), x.get("maps", "")] if v))
                rows.append(r); have.add(nm.lower()); n += 1
        save(o.file, rows); print(f"Imported {n} new leads ({len(rows)} total)."); return
    if o.cmd == "sent":
        r = find(rows, o.business)
        if r["status"] in ("sent",) and r["first_contact"]:
            r["followups"] = str(int(r["followups"] or 0) + 1)
        else:
            r["first_contact"] = r["first_contact"] or today.isoformat(); r["status"] = "sent"
        r["last_contact"] = today.isoformat(); r["channel"] = o.channel or r["channel"]
        done = int(r["followups"] or 0) >= MAX_FOLLOWUPS
        r["next_followup"] = "" if done else (today + timedelta(days=GAP)).isoformat()
        save(o.file, rows)
        print(f"Logged. {'No more follow-ups: mark it lost if they stay quiet.' if done else 'Next follow-up ' + r['next_followup']}"); return
    if o.cmd == "set":
        r = find(rows, o.business); r["status"] = o.status; r["last_contact"] = today.isoformat()
        if o.status in CLOSED or o.status in ("replied", "call_booked", "proposal_sent"): r["next_followup"] = ""
        if o.note: r["notes"] = (r["notes"] + " | " if r["notes"] else "") + f"{today}: {o.note}"
        save(o.file, rows); print(f"{r['business']} -> {o.status}")
        if o.status == "opted_out": print("Never contact them again. Add them to your do-not-contact list.")
        return
    if o.cmd == "today":
        due = [r for r in rows if r["next_followup"] and r["status"] not in CLOSED and r["next_followup"] <= today.isoformat()]
        fresh = [r for r in rows if r["status"] in ("new", "audited", "drafted")]
        print(f"Follow-ups due ({len(due)}):")
        for r in due: print(f"  - {r['business']} ({r['channel'] or 'channel?'}), follow-up #{int(r['followups'] or 0) + 1}, last {r['last_contact']}")
        print(f"\nReady to work ({len(fresh)}), best first:")
        fresh.sort(key=lambda r: (["drafted", "audited", "new"].index(r["status"]), r["phone"] == "" and r["email"] == ""))
        for r in fresh[:10]: print(f"  - [{r['status']}] {r['business']} · {r['trade']} · {r['phone'] or r['email'] or 'no contact yet'}")
        return
    if o.cmd == "stats":
        from collections import Counter
        c = Counter(r["status"] for r in rows); sent = sum(c[s] for s in STATUSES[3:])
        print(f"{len(rows)} leads"); [print(f"  {s:14} {c[s]}") for s in STATUSES if c[s]]
        if sent:
            replied = sum(c[s] for s in ["replied", "call_booked", "proposal_sent", "won", "lost"])
            print(f"\nReply rate {replied / sent:.0%} · won {c['won']} of {sent} contacted")
            won = [float(r["value"]) for r in rows if r["status"] == "won" and r["value"].replace('.', '', 1).isdigit()]
            if won: print(f"Revenue won: {sum(won):,.0f}")


if __name__ == "__main__":
    main()
