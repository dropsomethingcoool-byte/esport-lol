#!/usr/bin/env python3
"""Passage frontend des pages résultat/classement (FR+DE) en phase finale.

- Intro mise à jour (swiss terminé -> phase finale en cours).
- Ajout du bouton de phase « knockouts » (Phase finale / K.o.-Phase) en position active.
- date_modified = 2026-11-04.
"""
import json

TODAY = "2026-11-04"

EDITS = [
    {
        "path": "content/resultats.json",
        "old_intro": "<p>Le play-in est terminé. La prochaine phase, le <strong>swiss stage</strong>, démarre le <strong>vendredi 23 octobre</strong>.</p>",
        "new_intro": "<p>Le <strong>swiss stage</strong> et le <strong>play-in</strong> sont terminés. Place à la <strong>phase finale</strong> : quarts de finale, demi-finales et finale, tous disputés en Bo5.</p>",
        "old_toggle": '<div class="stage-toggle"><button class="stage-btn active" data-stage="swiss" type="button">Swiss stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div>',
        "new_toggle": '<div class="stage-toggle"><button class="stage-btn active" data-stage="knockouts" type="button">Phase finale</button><button class="stage-btn" data-stage="swiss" type="button">Swiss stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div>',
    },
    {
        "path": "content/classement.json",
        "old_intro": "<p>Le <strong>swiss stage</strong> débute le 23 octobre : le classement (victoires, défaites, éliminations) se remplira au fil des matchs.</p>",
        "new_intro": "<p>Le <strong>swiss stage</strong> est terminé. Le classement de la <strong>phase finale</strong> (quarts, demies, finale) se met à jour au fil des matchs — victoires, défaites et éliminations.</p>",
        "old_toggle": '<div class="stage-toggle"><button class="stage-btn active" data-stage="swiss" type="button">Swiss stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div>',
        "new_toggle": '<div class="stage-toggle"><button class="stage-btn active" data-stage="knockouts" type="button">Phase finale</button><button class="stage-btn" data-stage="swiss" type="button">Swiss stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div>',
    },
    {
        "path": "content/ergebnisse.json",
        "old_intro": "<p>Der Play-in ist beendet. Die Ergebnisse des <strong>Swiss Stage</strong> erscheinen hier live nach jedem Match.</p>",
        "new_intro": "<p>Der <strong>Swiss Stage</strong> ist beendet. Jetzt läuft die <strong>K.o.-Phase</strong> — die Ergebnisse der Viertelfinals, Halbfinals und des Finales erscheinen hier live.</p>",
        "old_toggle": '<div class="stage-toggle"><button class="stage-btn active" data-stage="swiss" type="button">Swiss Stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div>',
        "new_toggle": '<div class="stage-toggle"><button class="stage-btn active" data-stage="knockouts" type="button">K.o.-Phase</button><button class="stage-btn" data-stage="swiss" type="button">Swiss Stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div>',
    },
    {
        "path": "content/tabelle.json",
        "old_intro": "<p>Der <strong>Swiss Stage</strong> läuft: Die Tabelle füllt sich nach jedem Match mit Siegen, Niederlagen und Ausscheiden.</p>",
        "new_intro": "<p>Der <strong>Swiss Stage</strong> ist beendet. Die <strong>K.o.-Phase</strong> läuft — Siege, Niederlagen und Ausscheiden der K.o.-Runde.</p>",
        "old_toggle": '<div class="stage-toggle"><button class="stage-btn active" data-stage="swiss" type="button">Swiss Stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div>',
        "new_toggle": '<div class="stage-toggle"><button class="stage-btn active" data-stage="knockouts" type="button">K.o.-Phase</button><button class="stage-btn" data-stage="swiss" type="button">Swiss Stage</button><button class="stage-btn" data-stage="play_ins" type="button">Play-in</button></div>',
    },
]


def main():
    for e in EDITS:
        with open(e["path"], encoding="utf-8") as f:
            d = json.load(f)
        body = d["body"]
        assert e["old_intro"] in body, f"{e['path']}: intro introuvable"
        assert e["old_toggle"] in body, f"{e['path']}: toggle introuvable"
        body = body.replace(e["old_intro"], e["new_intro"], 1)
        body = body.replace(e["old_toggle"], e["new_toggle"], 1)
        d["body"] = body
        d["date_modified"] = TODAY
        with open(e["path"], "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"  OK {e['path']}")

    print("Done.")


if __name__ == "__main__":
    main()
