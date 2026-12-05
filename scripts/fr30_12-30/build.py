#!/usr/bin/env python3
"""Génère episode.json, lines.json, .srt et README.md pour Les 30 franchises 12/30 → 30/30.
Source unique : data.py (EPISODES). Lancer : python3 build.py"""
import json, os, re
from data import EPISODES

HERE = os.path.dirname(os.path.abspath(__file__))
CPS = 15.0  # caractères/s de la voix


def dur(text):
    return round(len(text) / CPS + 0.35, 1)


def ts(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build(ep):
    n, team, slug = ep["n"], ep["team"], ep["slug"]
    A, B, C = ep["cands"]
    lines = []

    def add(i, text, card=None, visual=None):
        d = {"id": i, "text": text, "dur": dur(text)}
        if card:
            d["card"] = card
        if visual:
            d["visual"] = visual
        lines.append(d)

    add("l01", ep["teaser"], {"type": "title", "title": ep["team_full"].upper()}, C["name"])
    add("l02", f"Le plus grand joueur de l'histoire {ep['de']} ? Trois candidats.",
        {"type": "title", "title": ep["team_full"].upper() + " :"}, C["name"])
    for k, (lab, X) in enumerate([("CANDIDAT N°1", A), ("CANDIDAT N°2", B)]):
        pre = "Premier candidat" if k == 0 else "Deuxième candidat"
        add(f"c{k+1}", f"{pre} : {X['name']}.",
            {"type": "candidate", "label": lab, "name": X["name"].upper(), "years": X["years"]},
            X["name"] + " (photo action)")
        for j, f in enumerate(X["facts"]):
            add(f"c{k+1}f{j+1}", f["say"],
                {"type": "stat", "kicker": f["kicker"], "title": f["title"], "tag": f["tag"], "en": f.get("en", "")},
                X["name"])
    add("tease", "Mais attends le numéro un.",
        {"type": "stat", "kicker": "MAIS ATTENDS", "title": "LE N°1", "tag": ""}, C["name"])
    add("n1", f"Et le numéro un : {C['name']}.",
        {"type": "candidate", "label": "LE N°1", "name": C["name"].upper(), "years": C["years"]},
        C["name"] + " (photo action)")
    for j, f in enumerate(C["facts"]):
        add(f"n1f{j+1}", f["say"],
            {"type": "stat", "kicker": f["kicker"], "title": f["title"], "tag": f["tag"], "en": f.get("en", "")},
            C["name"])
    add("cta", ep.get("cta", "D'accord ? Sinon, donne ton choix en commentaire."),
        {"type": "stat", "kicker": "ET TOI ?", "title": "TON CHOIX", "tag": "en commentaire"}, C["name"])
    outro = ep.get("outro", {"top": "30 FRANCHISES", "sub": "1 PAR JOUR", "tag": "abonne-toi"})
    lines.append({"id": "outro", "text": "", "dur": 2.5,
                  "card": {"type": "outro", **outro, "handle": "@extrahoops"}, "visual": C["name"]})

    total = round(sum(l["dur"] for l in lines) + 0.15 * len(lines), 1)
    tag = ep["hashtag"]
    capt = {
        "instagram_facebook": f"Le plus grand joueur de l'histoire {ep['de']} ?\n{A['name']}, {B['name']}… ou un autre ? Ton n°1 en commentaire.\n#extrahoops #nba #basket #les30franchises #{tag}",
        "tiktok": f"Le n°1 de l'histoire {ep['de']} ? #nba #basket #les30franchises #{tag}",
        "youtube_title": f"Le plus grand joueur de l'histoire {ep['de']} ?",
        "youtube_description": f"Les 30 franchises, épisode {n}/30 : {ep['team_full']}. Ton n°1 en commentaire. #nba #basket #shorts",
    }
    assert len(capt["youtube_title"]) < 60, capt["youtube_title"]
    episode = {
        "series": "Les 30 franchises",
        "episode": n,
        "slug": slug,
        "publish": ep["publish"],
        "header": f"LES 30 FRANCHISES · {n}/30",
        "team": ep["team_full"],
        "voice_total_s": total,
        "lines": lines,
        "assets_needed": {
            "cutouts": [C["name"], A["name"], B["name"]],
            "action_photos": [A["name"], B["name"], C["name"]],
            "team_logo": ep["team_full"],
        },
        "captions": capt,
        "sources": ep["sources"],
    }
    d = os.path.join(HERE, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "episode.json"), "w") as fh:
        json.dump(episode, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(d, "lines.json"), "w") as fh:
        json.dump([{"id": l["id"], "text": l["text"], "dur": l["dur"]} for l in lines if l["text"]],
                  fh, ensure_ascii=False, indent=1)
    t, srt, k = 0.25, [], 1
    for l in lines:
        if l["text"]:
            srt.append(f"{k}\n{ts(t)} --> {ts(t + l['dur'])}\n{l['text']}\n")
            k += 1
        t += l["dur"] + 0.15
    with open(os.path.join(d, f"{slug}.srt"), "w") as fh:
        fh.write("\n".join(srt))
    return episode


def readme(eps):
    out = ["# Les 30 franchises — épisodes 12 à 30 (21h00, du 7/12 au 25/12/2026)", "",
           "Format calqué sur `videos/fr30_11-thunder.mp4` : accroche sur le n°1 → « Le plus grand joueur de l'histoire de X ? Trois candidats » → candidat 1 (2 cartes) → candidat 2 (2 cartes) → « Mais attends le numéro un » → n°1 (3 cartes) → question → outro « 30 FRANCHISES / 1 PAR JOUR / abonne-toi / @extrahoops ».",
           "Bandeau haut : `LES 30 FRANCHISES · N/30`. Cartes `stat` = kicker (petit) / titre (géant rouge) / tag (pastille rouge) / ligne EN.",
           "Durées = cible voix (≈15 caractères/s). Faits vérifiés sur 2 sources (voir `sources` de chaque episode.json).", ""]
    for e in eps:
        out.append(f"## {e['episode']}/30 · {e['publish']} · {e['team']}  (`{e['slug']}`, voix ≈ {e['voice_total_s']} s)")
        for l in e["lines"]:
            if not l["text"]:
                continue
            c = l.get("card", {})
            if c.get("type") == "stat":
                cs = f"  **[{c['kicker']} / {c['title']} / {c['tag']}" + (f" / {c['en']}" if c.get('en') else "") + "]**"
            elif c.get("type") == "candidate":
                cs = f"  **[{c['label']} · {c['name']} · {c['years']}]**"
            else:
                cs = ""
            out.append(f"- {l['text']}{cs}")
        a = e["assets_needed"]
        out.append(f"\n*Détourages :* {', '.join(a['cutouts'])} · *photos action :* {', '.join(a['action_photos'])}  ")
        out.append(f"*YouTube :* {e['captions']['youtube_title']}  ")
        out.append("*Sources :* " + " · ".join(e["sources"]) + "\n")
    with open(os.path.join(HERE, "README.md"), "w") as fh:
        fh.write("\n".join(out))


if __name__ == "__main__":
    eps = [build(e) for e in EPISODES]
    readme(eps)
    for e in eps:
        print(e["episode"], e["slug"], e["voice_total_s"], "s")
