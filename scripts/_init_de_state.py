#!/usr/bin/env python3
"""Initialise data/de_recap_state.json avec tous les matchs déjà terminés
(pour que le cron allemand ne backfill PAS l'historique)."""
import json
import os
import sys

ROOT = "/Users/charlesploteau/esport-lol-cleanup-20261015_161248/workdir"
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import cloud_recap  # noqa: E402

live = json.load(open(os.path.join(ROOT, "data", "live.json"), encoding="utf-8"))
ids = {m["id"] for (_, _, m) in cloud_recap.completed_matches(live)}
STATE = os.path.join(ROOT, "data", "de_recap_state.json")
json.dump(sorted(ids), open(STATE, "w", encoding="utf-8"))
print("state initialisé :", len(ids), "matchs déjà terminés (pas de backfill)")
