#!/usr/bin/env python3
"""Build a compact searchable index from Cricsheet's free JSON archive."""
import json, urllib.request, zipfile, io, os
URL = "https://cricsheet.org/downloads/all_json.zip"
os.makedirs("data", exist_ok=True)
req = urllib.request.Request(URL, headers={"User-Agent":"WorldCricketHub/1.0"})
with urllib.request.urlopen(req, timeout=180) as response:
    archive = zipfile.ZipFile(io.BytesIO(response.read()))
matches, players = [], {}
for name in archive.namelist():
    if not name.lower().endswith(".json") or name.endswith("/"):
        continue
    try:
        raw = json.loads(archive.read(name))
        info = raw.get("info", {})
        teams = info.get("teams", [])
        dates = info.get("dates", [])
        outcome = info.get("outcome", {})
        event = info.get("event", {}) or {}
        match = {
            "id": name.rsplit("/",1)[-1].removesuffix(".json"),
            "date": str(dates[0]) if dates else "",
            "teams": teams,
            "gender": info.get("gender", "unknown"),
            "format": info.get("match_type", "unknown"),
            "competition": event.get("name", "International / other"),
            "venue": info.get("venue", "Unknown venue"),
            "city": info.get("city", ""),
            "winner": outcome.get("winner", ""),
            "playerOfMatch": ", ".join(info.get("player_of_match", [])),
            "ballsAvailable": bool(raw.get("innings"))
        }
        matches.append(match)
        for side, names_list in (info.get("players", {}) or {}).items():
            for player in names_list:
                players[player] = players.get(player, set())
                players[player].add(side)
    except Exception as exc:
        print("Skipped", name, str(exc))
matches.sort(key=lambda x: x["date"], reverse=True)
player_rows = [{"name": n, "teams": sorted(t)} for n,t in sorted(players.items())]
with open("data/cricsheet-matches.json","w",encoding="utf-8") as f:
    json.dump({"source":"Cricsheet","sourceUrl":"https://cricsheet.org/","generatedAt":__import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),"count":len(matches),"matches":matches},f,ensure_ascii=False,separators=(",",":"))
with open("data/cricsheet-players.json","w",encoding="utf-8") as f:
    json.dump({"source":"Cricsheet","count":len(player_rows),"players":player_rows},f,ensure_ascii=False,separators=(",",":"))
print("Indexed",len(matches),"matches and",len(player_rows),"player names")
