#!/usr/bin/env python3
import os, csv, argparse, requests

BASE = "https://api.zoom.us/v2"
HEADERS = {"Authorization": f"Bearer {os.environ.get('ZOOM_TOKEN')}"}

def list_meetings(user_id, start, end):
    r = requests.get(f"{BASE}/report/users/{user_id}/meetings?from={start}&to={end}", headers=HEADERS)
    r.raise_for_status()
    return r.json().get("meetings", [])

def list_participants(meeting_id):
    r = requests.get(f"{BASE}/report/meetings/{meeting_id}/participants", headers=HEADERS)
    r.raise_for_status()
    return r.json().get("participants", [])

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", required=True, help="userId or 'me'")
    ap.add_argument("--from", dest="start")
    ap.add_argument("--to", dest="end")
    ap.add_argument("--out", default="zoom.csv")
    args = ap.parse_args()

    meetings = list_meetings(args.user, args.start, args.end)
    rows = []
    for m in meetings:
        parts = list_participants(m["id"])
        for p in parts:
            rows.append({
                "meeting_id": m["id"],
                "topic": m.get("topic",""),
                "start_time": m.get("start_time",""),
                "user_name": p.get("name",""),
                "user_email": p.get("user_email",""),
                "duration": p.get("duration","")
            })

    with open(args.out,"w",newline="") as f:
        if rows:
            w = csv.DictWriter(f, fieldnames=rows[0].keys())
            w.writeheader()
            w.writerows(rows)
        else:
            w = csv.writer(f); w.writerow(["meeting_id","topic","start_time","user_name","user_email","duration"])
    print(f"[OK] Wrote {len(rows)} rows to {args.out}")
