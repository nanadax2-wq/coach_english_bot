"""
Coach English PRO MAX — cœur partagé par le bot Telegram et le site web.

Contient tout ce qui doit être identique des deux côtés : les 154 verbes du livre,
la correction des réponses, les examens, les classements, les statistiques, la voix
(Edge-TTS) et la base de données.

Variables d'environnement :
    DATABASE_URL   (optionnel)  PostgreSQL (ex. Neon). Sans elle : SQLite local.
    DATABASE_PATH  (optionnel)  fichier SQLite, défaut : coach_english.db
    DATA_FILE      (optionnel)  ancien user_data.json, importé automatiquement si la base est vide
    CREATOR_NAME   (optionnel)  nom affiché comme créateur, défaut : DAX - @Danajos12
    PUBLIC_URL     (optionnel)  adresse publique du site (Render la fournit via RENDER_EXTERNAL_URL)
    TTS_VOICE / TTS_VOICE_FR    voix Edge-TTS (anglais / français)
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import logging
import os
import random
import re
import secrets
import sqlite3
import threading
import time
import unicodedata
from collections import OrderedDict
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

try:  # .env facultatif : en production (Render) les variables viennent de l'hébergeur
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

import edge_tts

logger = logging.getLogger("coach_english")

# ============================================================================
# Configuration
# ============================================================================

APP_NAME = "Coach English PRO MAX"
VERSION = "7.0"
CREATOR_NAME = (os.getenv("CREATOR_NAME") or "DAX - @Danajos12").strip() or "DAX - @Danajos12"

ADMIN_IDS = {p.strip() for p in (os.getenv("ADMIN_IDS") or "").split(",") if p.strip().isdigit()}


def _contact(env_name: str, default: str) -> str:
    """Adresse https uniquement (les autres schémas sont ignorés)."""
    value = (os.getenv(env_name) or default).strip()
    return value if value.startswith("https://") else ""


# Liens du créateur (modifiables par variables d'environnement)
CONTACTS: list[tuple[str, str]] = [
    (label, url)
    for label, url in (
        ("Facebook", _contact("FACEBOOK_URL", "https://www.facebook.com/profile.php?id=61586696776680")),
        ("WhatsApp", _contact("WHATSAPP_URL", "https://wa.me/22943110368")),
        ("Telegram", _contact("TELEGRAM_URL", "https://t.me/Danajos12")),
    )
    if url
]

DATABASE_URL = (os.getenv("DATABASE_URL") or "").strip()
DATABASE_PATH = Path(os.getenv("DATABASE_PATH") or "coach_english.db")
LEGACY_JSON_PATH = Path(os.getenv("DATA_FILE") or "user_data.json")

TTS_VOICE = os.getenv("TTS_VOICE", "en-US-AriaNeural")
TTS_VOICE_FR = os.getenv("TTS_VOICE_FR", "fr-FR-DeniseNeural")

QUIZ_SIZE = 10
REVISION_SIZE = 10
LEADERBOARD_SIZE = 10
POINTS_PER_ANSWER = 10
MAX_NAME_LENGTH = 24

TTS_MAX_CHARS = 400
TTS_TIMEOUT = 20.0  # secondes, par tentative
TTS_RETRIES = 2
TTS_CACHE_SIZE = 256


def site_url() -> str:
    """Adresse publique du site, sans « / » final (vide si inconnue)."""
    return (os.getenv("PUBLIC_URL") or os.getenv("RENDER_EXTERNAL_URL") or "").strip().rstrip("/")


# ============================================================================
# Verbes : base, prétérit, participe passé, traduction, groupe (1 à 5)
# Source : E.L.L - Grammar, pages 045 à 051 (vérifiée ligne par ligne).
# ============================================================================

VERBS: list[dict[str, Any]] = [
    {"base": "awake", "past": "awoke", "pp": ["awoken"], "fr": "(se) réveiller", "group": "3"},
    {"base": "bear", "past": "bore", "pp": ["borne"], "fr": "supporter", "group": "5"},
    {"base": "beat", "past": "beat", "pp": ["beaten"], "fr": "battre", "group": "3"},
    {"base": "become", "past": "became", "pp": ["become"], "fr": "devenir", "group": "5"},
    {"base": "begin", "past": "began", "pp": ["begun"], "fr": "commencer", "group": "4"},
    {"base": "bend", "past": "bent", "pp": ["bent"], "fr": "(se) courber", "group": "2"},
    {"base": "bet", "past": "bet", "pp": ["bet"], "fr": "parier", "group": "1"},
    {"base": "bid", "past": "bid", "pp": ["bid"], "fr": "offrir (un prix)", "group": "1"},
    {"base": "bind", "past": "bound", "pp": ["bound"], "fr": "lier, relier", "alt_fr": ["attacher"], "group": "2"},
    {"base": "bite", "past": "bit", "pp": ["bitten"], "fr": "mordre", "group": "3"},
    {"base": "bleed", "past": "bled", "pp": ["bled"], "fr": "saigner", "group": "2"},
    {"base": "blow", "past": "blew", "pp": ["blown"], "fr": "souffler", "group": "5"},
    {"base": "break", "past": "broke", "pp": ["broken"], "fr": "casser", "alt_fr": ["briser"], "group": "3"},
    {"base": "breed", "past": "bred", "pp": ["bred"], "fr": "élever (du bétail)", "group": "2"},
    {"base": "bring", "past": "brought", "pp": ["brought"], "fr": "apporter", "group": "2"},
    {"base": "build", "past": "built", "pp": ["built"], "fr": "construire", "group": "2"},
    {"base": "burn", "past": "burnt", "pp": ["burnt"], "fr": "brûler", "group": "2"},
    {"base": "burst", "past": "burst", "pp": ["burst"], "fr": "éclater", "alt_fr": ["crever"], "group": "1"},
    {"base": "buy", "past": "bought", "pp": ["bought"], "fr": "acheter", "group": "2"},
    {"base": "cast", "past": "cast", "pp": ["cast"], "fr": "jeter", "group": "1"},
    {"base": "catch", "past": "caught", "pp": ["caught"], "fr": "attraper", "group": "2"},
    {"base": "choose", "past": "chose", "pp": ["chosen"], "fr": "choisir", "group": "3"},
    {"base": "cling", "past": "clung", "pp": ["clung"], "fr": "s'accrocher", "alt_fr": ["se cramponner"], "group": "2"},
    {"base": "come", "past": "came", "pp": ["come"], "fr": "venir", "group": "5"},
    {"base": "cost", "past": "cost", "pp": ["cost"], "fr": "coûter", "group": "1"},
    {"base": "creep", "past": "crept", "pp": ["crept"], "fr": "ramper", "group": "2"},
    {"base": "cut", "past": "cut", "pp": ["cut"], "fr": "couper", "group": "1"},
    {"base": "deal", "past": "dealt", "pp": ["dealt"], "fr": "distribuer", "alt_fr": ["traiter"], "group": "2"},
    {"base": "dig", "past": "dug", "pp": ["dug"], "fr": "creuser", "group": "2"},
    {"base": "do", "past": "did", "pp": ["done"], "fr": "faire", "group": "5"},
    {"base": "draw", "past": "drew", "pp": ["drawn"], "fr": "dessiner", "alt_fr": ["tirer"], "group": "5"},
    {"base": "dream", "past": "dreamt", "pp": ["dreamt"], "fr": "rêver", "group": "2"},
    {"base": "drink", "past": "drank", "pp": ["drunk"], "fr": "boire", "group": "4"},
    {"base": "drive", "past": "drove", "pp": ["driven"], "fr": "conduire", "group": "3"},
    {"base": "dwell", "past": "dwelt", "pp": ["dwelt"], "fr": "habiter", "alt_fr": ["demeurer"], "group": "2"},
    {"base": "eat", "past": "ate", "pp": ["eaten"], "fr": "manger", "group": "3"},
    {"base": "fall", "past": "fell", "pp": ["fallen"], "fr": "tomber", "group": "3"},
    {"base": "feed", "past": "fed", "pp": ["fed"], "fr": "nourrir", "group": "2"},
    {"base": "feel", "past": "felt", "pp": ["felt"], "fr": "sentir, éprouver", "group": "2"},
    {"base": "fight", "past": "fought", "pp": ["fought"], "fr": "combattre", "alt_fr": ["se battre"], "group": "2"},
    {"base": "find", "past": "found", "pp": ["found"], "fr": "trouver", "group": "2"},
    {"base": "flee", "past": "fled", "pp": ["fled"], "fr": "s'enfuir", "group": "2"},
    {"base": "fling", "past": "flung", "pp": ["flung"], "fr": "jeter violemment", "alt_fr": ["lancer", "jeter"], "group": "2"},
    {"base": "fly", "past": "flew", "pp": ["flown"], "fr": "voler", "group": "5"},
    {"base": "forbid", "past": "forbade", "pp": ["forbidden"], "fr": "interdire", "group": "3"},
    {"base": "forget", "past": "forgot", "pp": ["forgotten"], "fr": "oublier", "group": "3"},
    {"base": "forgive", "past": "forgave", "pp": ["forgiven"], "fr": "pardonner", "alt_fr": ["pardoner"], "group": "3"},
    {"base": "freeze", "past": "froze", "pp": ["frozen"], "fr": "geler", "group": "3"},
    {"base": "get", "past": "got", "pp": ["got"], "fr": "obtenir", "alt_fr": ["recevoir"], "group": "2"},
    {"base": "give", "past": "gave", "pp": ["given"], "fr": "donner", "group": "3"},
    {"base": "go", "past": "went", "pp": ["gone"], "fr": "aller", "group": "5"},
    {"base": "grind", "past": "ground", "pp": ["ground"], "fr": "moudre", "alt_fr": ["broyer"], "group": "2"},
    {"base": "grow", "past": "grew", "pp": ["grown"], "fr": "grandir", "alt_fr": ["pousser"], "group": "5"},
    {"base": "hang", "past": "hung", "pp": ["hung"], "fr": "pendre, accrocher", "group": "2"},
    {"base": "have", "past": "had", "pp": ["had"], "fr": "avoir", "group": "2"},
    {"base": "hear", "past": "heard", "pp": ["heard"], "fr": "entendre", "group": "2"},
    {"base": "hide", "past": "hid", "pp": ["hidden"], "fr": "(se) cacher", "group": "3"},
    {"base": "hit", "past": "hit", "pp": ["hit"], "fr": "frapper, atteindre", "group": "1"},
    {"base": "hold", "past": "held", "pp": ["held"], "fr": "tenir", "group": "2"},
    {"base": "hurt", "past": "hurt", "pp": ["hurt"], "fr": "blesser", "alt_fr": ["faire mal"], "group": "1"},
    {"base": "keep", "past": "kept", "pp": ["kept"], "fr": "garder", "group": "2"},
    {"base": "kneel", "past": "knelt", "pp": ["knelt"], "fr": "s'agenouiller", "group": "2"},
    {"base": "know", "past": "knew", "pp": ["known"], "fr": "savoir, connaître", "group": "5"},
    {"base": "lay", "past": "laid", "pp": ["laid"], "fr": "poser à plat", "alt_fr": ["poser", "étendre"], "group": "2"},
    {"base": "lead", "past": "led", "pp": ["led"], "fr": "mener", "alt_fr": ["conduire"], "group": "2"},
    {"base": "lean", "past": "leant", "pp": ["leant"], "fr": "s'appuyer", "group": "2"},
    {"base": "leap", "past": "leapt", "pp": ["leapt"], "fr": "sauter", "alt_fr": ["bondir"], "group": "2"},
    {"base": "learn", "past": "learnt", "pp": ["learnt"], "fr": "apprendre", "group": "2"},
    {"base": "leave", "past": "left", "pp": ["left"], "fr": "laisser, quitter", "alt_fr": ["partir"], "group": "2"},
    {"base": "lend", "past": "lent", "pp": ["lent"], "fr": "prêter", "group": "2"},
    {"base": "let", "past": "let", "pp": ["let"], "fr": "permettre, louer", "alt_fr": ["laisser"], "group": "1"},
    {"base": "lie", "past": "lay", "pp": ["lain"], "fr": "être étendu", "group": "5"},
    {"base": "light", "past": "lit", "pp": ["lit"], "fr": "allumer", "alt_fr": ["éclairer"], "group": "2"},
    {"base": "lose", "past": "lost", "pp": ["lost"], "fr": "perdre", "group": "2"},
    {"base": "make", "past": "made", "pp": ["made"], "fr": "faire, fabriquer", "group": "2"},
    {"base": "mean", "past": "meant", "pp": ["meant"], "fr": "signifier", "alt_fr": ["vouloir dire"], "group": "2"},
    {"base": "meet", "past": "met", "pp": ["met"], "fr": "(se) rencontrer", "group": "2"},
    {"base": "pay", "past": "paid", "pp": ["paid"], "fr": "payer", "group": "2"},
    {"base": "put", "past": "put", "pp": ["put"], "fr": "mettre", "group": "1"},
    {"base": "quit", "past": "quit", "pp": ["quit"], "fr": "cesser (de)", "alt_fr": ["quitter"], "group": "1"},
    {"base": "read", "past": "read", "pp": ["read"], "fr": "lire", "group": "1"},
    {"base": "rid", "past": "rid", "pp": ["rid"], "fr": "débarrasser", "group": "1"},
    {"base": "ride", "past": "rode", "pp": ["ridden"], "fr": "chevaucher", "alt_fr": ["monter"], "group": "3"},
    {"base": "ring", "past": "rang", "pp": ["rung"], "fr": "sonner", "alt_fr": ["téléphoner"], "group": "4"},
    {"base": "rise", "past": "rose", "pp": ["risen"], "fr": "s'élever, se lever", "alt_fr": ["monter"], "group": "3"},
    {"base": "run", "past": "ran", "pp": ["run"], "fr": "courir", "group": "5"},
    {"base": "saw", "past": "sawed", "pp": ["sawn"], "fr": "scier", "group": "5"},
    {"base": "say", "past": "said", "pp": ["said"], "fr": "dire", "group": "2"},
    {"base": "see", "past": "saw", "pp": ["seen"], "fr": "voir", "group": "3"},
    {"base": "seek", "past": "sought", "pp": ["sought"], "fr": "chercher", "alt_fr": ["rechercher"], "group": "2"},
    {"base": "sell", "past": "sold", "pp": ["sold"], "fr": "vendre", "group": "2"},
    {"base": "send", "past": "sent", "pp": ["sent"], "fr": "envoyer", "group": "2"},
    {"base": "set", "past": "set", "pp": ["set"], "fr": "fixer", "alt_fr": ["mettre", "placer"], "group": "1"},
    {"base": "sew", "past": "sewed", "pp": ["sewn"], "fr": "coudre", "group": "5"},
    {"base": "shake", "past": "shook", "pp": ["shaken"], "fr": "secouer", "alt_fr": ["trembler"], "group": "3"},
    {"base": "shear", "past": "sheared", "pp": ["shorn"], "fr": "tondre (des moutons)", "group": "5"},
    {"base": "shed", "past": "shed", "pp": ["shed"], "fr": "verser (des larmes)", "alt_fr": ["répandre"], "group": "1"},
    {"base": "shine", "past": "shone", "pp": ["shone"], "fr": "briller", "group": "2"},
    {"base": "shoe", "past": "shod", "pp": ["shod"], "fr": "ferrer, chausser", "group": "2"},
    {"base": "shoot", "past": "shot", "pp": ["shot"], "fr": "tirer", "alt_fr": ["fusiller"], "group": "2"},
    {"base": "show", "past": "showed", "pp": ["shown"], "fr": "montrer", "group": "5"},
    {"base": "shrink", "past": "shrank", "pp": ["shrunk"], "fr": "rétrécir", "group": "4"},
    {"base": "shut", "past": "shut", "pp": ["shut"], "fr": "fermer", "group": "1"},
    {"base": "sing", "past": "sang", "pp": ["sung"], "fr": "chanter", "group": "4"},
    {"base": "sink", "past": "sank", "pp": ["sunk"], "fr": "couler", "alt_fr": ["sombrer"], "group": "4"},
    {"base": "sit", "past": "sat", "pp": ["sat"], "fr": "être assis", "alt_fr": ["s'asseoir"], "group": "2"},
    {"base": "sleep", "past": "slept", "pp": ["slept"], "fr": "dormir", "group": "2"},
    {"base": "slide", "past": "slid", "pp": ["slid"], "fr": "glisser", "group": "2"},
    {"base": "sling", "past": "slung", "pp": ["slung"], "fr": "lancer (avec force)", "alt_fr": ["jeter"], "group": "2"},
    {"base": "slink", "past": "slunk", "pp": ["slunk"], "fr": "aller furtivement", "alt_fr": ["s'éclipser", "s'en aller furtivement"], "group": "2"},
    {"base": "slit", "past": "slit", "pp": ["slit"], "fr": "fendre, inciser", "group": "1"},
    {"base": "smell", "past": "smelt", "pp": ["smelt"], "fr": "sentir (odorat)", "group": "2"},
    {"base": "sow", "past": "sowed", "pp": ["sown"], "fr": "semer", "group": "5"},
    {"base": "speak", "past": "spoke", "pp": ["spoken"], "fr": "parler", "group": "3"},
    {"base": "speed", "past": "sped", "pp": ["sped"], "fr": "aller à toute vitesse", "alt_fr": ["aller vite"], "group": "2"},
    {"base": "spell", "past": "spelt", "pp": ["spelt"], "fr": "épeler", "group": "2"},
    {"base": "spend", "past": "spent", "pp": ["spent"], "fr": "dépenser", "alt_fr": ["passer"], "group": "2"},
    {"base": "spill", "past": "spilt", "pp": ["spilt"], "fr": "renverser (un liquide)", "group": "2"},
    {"base": "spit", "past": "spat", "pp": ["spat"], "fr": "cracher", "group": "2"},
    {"base": "split", "past": "split", "pp": ["split"], "fr": "fendre", "alt_fr": ["fender", "diviser"], "group": "1"},
    {"base": "spoil", "past": "spoilt", "pp": ["spoilt"], "fr": "gâcher, gâter", "alt_fr": ["abîmer"], "group": "2"},
    {"base": "spread", "past": "spread", "pp": ["spread"], "fr": "répandre", "alt_fr": ["étaler"], "group": "1"},
    {"base": "spring", "past": "sprang", "pp": ["sprung"], "fr": "jaillir, bondir", "alt_fr": ["sauter"], "group": "4"},
    {"base": "stand", "past": "stood", "pp": ["stood"], "fr": "être debout", "group": "2"},
    {"base": "steal", "past": "stole", "pp": ["stolen"], "fr": "voler, dérober", "group": "3"},
    {"base": "stick", "past": "stuck", "pp": ["stuck"], "fr": "coller", "group": "2"},
    {"base": "sting", "past": "stung", "pp": ["stung"], "fr": "piquer", "group": "2"},
    {"base": "stink", "past": "stank", "pp": ["stunk"], "fr": "puer", "group": "4"},
    {"base": "stride", "past": "strode", "pp": ["stridden"], "fr": "marcher à grands pas", "group": "3"},
    {"base": "strike", "past": "struck", "pp": ["struck"], "fr": "frapper", "group": "2"},
    {"base": "string", "past": "strung", "pp": ["strung"], "fr": "enfiler, tendre (une corde)", "alt_fr": ["attacher"], "group": "2"},
    {"base": "strive", "past": "strove", "pp": ["striven"], "fr": "s'efforcer", "group": "3"},
    {"base": "swear", "past": "swore", "pp": ["sworn"], "fr": "jurer", "group": "5"},
    {"base": "sweep", "past": "swept", "pp": ["swept"], "fr": "balayer", "group": "2"},
    {"base": "swell", "past": "swelled", "pp": ["swollen"], "fr": "enfler", "alt_fr": ["gonfler"], "group": "5"},
    {"base": "swim", "past": "swam", "pp": ["swum"], "fr": "nager", "group": "4"},
    {"base": "swing", "past": "swung", "pp": ["swung"], "fr": "se balancer", "alt_fr": ["balancer"], "group": "2"},
    {"base": "take", "past": "took", "pp": ["taken"], "fr": "prendre", "group": "3"},
    {"base": "teach", "past": "taught", "pp": ["taught"], "fr": "enseigner", "group": "2"},
    {"base": "tear", "past": "tore", "pp": ["torn"], "fr": "déchirer", "group": "5"},
    {"base": "tell", "past": "told", "pp": ["told"], "fr": "dire, raconter", "group": "2"},
    {"base": "think", "past": "thought", "pp": ["thought"], "fr": "penser", "group": "2"},
    {"base": "throw", "past": "threw", "pp": ["thrown"], "fr": "jeter", "alt_fr": ["lancer"], "group": "5"},
    {"base": "thrust", "past": "thrust", "pp": ["thrust"], "fr": "enfoncer", "alt_fr": ["pousser"], "group": "1"},
    {"base": "tread", "past": "trod", "pp": ["trodden"], "fr": "fouler aux pieds", "alt_fr": ["marcher", "piétiner"], "group": "3"},
    {"base": "understand", "past": "understood", "pp": ["understood"], "fr": "comprendre", "group": "2"},
    {"base": "wake", "past": "woke", "pp": ["woken"], "fr": "(se) réveiller", "group": "3"},
    {"base": "wear", "past": "wore", "pp": ["worn"], "fr": "porter (des vêtements)", "group": "5"},
    {"base": "weave", "past": "wove", "pp": ["woven"], "fr": "tisser", "group": "3"},
    {"base": "weep", "past": "wept", "pp": ["wept"], "fr": "pleurer", "group": "2"},
    {"base": "win", "past": "won", "pp": ["won"], "fr": "gagner", "group": "2"},
    {"base": "wind", "past": "wound", "pp": ["wound"], "fr": "enrouler", "group": "2"},
    {"base": "wring", "past": "wrung", "pp": ["wrung"], "fr": "tordre", "group": "2"},
    {"base": "write", "past": "wrote", "pp": ["written"], "fr": "écrire", "group": "3"},
]

GROUP_NAMES: dict[str, str] = {
    "1": "1️⃣ Forme identique (base = past = participe)",
    "2": "2️⃣ Passé = participe passé",
    "3": "3️⃣ Participes passés en -EN",
    "4": "4️⃣ Modèle I – A – U",
    "5": "5️⃣ Autres verbes irréguliers",
}
GROUP_PLAIN: dict[str, str] = {key: name.split(" ", 1)[1] for key, name in GROUP_NAMES.items()}
ALL_GROUPS = "ALL"
HARD_GROUP = "HARD"  # verbes ratés par l'utilisateur (pas un groupe du livre)
WEAK_MISS = 2  # points ajoutés à une erreur
WEAK_MAX = 6

# Variantes également acceptées (britannique / américain, formes régulières).
ALT_PAST: dict[str, list[str]] = {
    "burn": ["burned"], "dream": ["dreamed"], "dwell": ["dwelled"],
    "kneel": ["kneeled"], "lean": ["leaned"], "leap": ["leaped"],
    "learn": ["learned"], "light": ["lighted"], "smell": ["smelled"],
    "speed": ["speeded"], "spell": ["spelled"], "spill": ["spilled"],
    "spoil": ["spoiled"], "spit": ["spit"], "shoe": ["shoed"],
}
ALT_PP: dict[str, list[str]] = {
    "burn": ["burned"], "dream": ["dreamed"], "dwell": ["dwelled"],
    "kneel": ["kneeled"], "lean": ["leaned"], "leap": ["leaped"],
    "learn": ["learned"], "light": ["lighted"], "smell": ["smelled"],
    "speed": ["speeded"], "spell": ["spelled"], "spill": ["spilled"],
    "spoil": ["spoiled"], "spit": ["spit"], "shoe": ["shoed"],
    "get": ["gotten"], "show": ["showed"], "sew": ["sewed"], "sow": ["sowed"],
    "swell": ["swelled"], "shear": ["sheared"], "saw": ["sawed"],
}


def _prepare_verbs() -> None:
    """Ajoute à chaque verbe la liste complète des formes acceptées."""
    for verb in VERBS:
        base = verb["base"]
        verb["past_all"] = [verb["past"], *[f for f in ALT_PAST.get(base, []) if f != verb["past"]]]
        verb["pp_all"] = [*verb["pp"], *[f for f in ALT_PP.get(base, []) if f not in verb["pp"]]]


_prepare_verbs()
VERB_INDEX: dict[str, dict[str, Any]] = {v["base"]: v for v in VERBS}


# ============================================================================
# Utilitaires de texte
# ============================================================================

_PARENTHESES = re.compile(r"\s*\([^)]*\)")
CONTROL_CHARS = re.compile(r"[\x00-\x1f\x7f]")


def normalize(value: str) -> str:
    cleaned = value.strip().lower().replace("’", "'").replace("‘", "'")
    decomposed = unicodedata.normalize("NFD", cleaned)
    without_accents = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return " ".join(without_accents.split())


def accepted_forms(value: str) -> set[str]:
    """Formes acceptées pour une traduction du livre.

    'lier, relier'      -> lier | relier | lier, relier
    'offrir (un prix)'  -> offrir | offrir un prix
    '(se) réveiller'    -> réveiller | se réveiller
    """
    forms: set[str] = set()
    for part in re.split(r"[/,]", value):
        for variant in (part, _PARENTHESES.sub("", part), part.replace("(", "").replace(")", "")):
            normalized = normalize(variant)
            if normalized:
                forms.add(normalized)
    full = normalize(value)
    if full:
        forms.add(full)
    return forms


def matches(user_input: str, expected: Iterable[str]) -> bool:
    answer = normalize(user_input)
    return any(answer in accepted_forms(item) for item in expected)


def split_answer(raw: str) -> list[str]:
    """Découpe 'went - gone - lier, relier'. La virgule ne sépare que si les tirets ne suffisent pas."""
    text = raw.strip()
    strict = [part.strip() for part in re.split(r"[-–—;\n]+", text) if part.strip()]
    if len(strict) == 3:
        return strict
    loose = [part.strip() for part in re.split(r"[-–—,;\n]+", text) if part.strip()]
    return loose if len(loose) == 3 else strict


def first_fr(verb: dict[str, Any]) -> str:
    return re.split(r"[/,]", verb["fr"])[0].strip()


def fmt_past(verb: dict[str, Any]) -> str:
    """Forme du livre (les variantes de ALT_PAST restent acceptées mais ne sont pas affichées)."""
    return verb["past"]


def fmt_pp(verb: dict[str, Any]) -> str:
    return "/".join(verb["pp"])


def normalize_group_key(key: str) -> str | None:
    cleaned = key.strip().upper()
    if cleaned in (ALL_GROUPS, HARD_GROUP) or cleaned in GROUP_NAMES:
        return cleaned
    return None


def group_title(group_key: str) -> str:
    if group_key == ALL_GROUPS:
        return "Tous les verbes"
    if group_key == HARD_GROUP:
        return "Verbes à revoir"
    return GROUP_PLAIN[group_key]


def verbs_for(group_key: str) -> list[dict[str, Any]]:
    if group_key == ALL_GROUPS:
        return list(VERBS)
    return [v for v in VERBS if v["group"] == group_key]


def hard_verbs(user: dict[str, Any], size: int) -> list[dict[str, Any]]:
    """Verbes les plus ratés d'abord (à égalité : ordre aléatoire)."""
    weak = user["weak"]
    pool = [v for v in VERBS if weak.get(v["base"], 0) > 0]
    random.shuffle(pool)
    pool.sort(key=lambda v: -weak[v["base"]])
    return pool[:size]


def draw_cycle(
    verbs: list[dict[str, Any]], seen: set[str], size: int
) -> tuple[list[dict[str, Any]], set[str]]:
    """Tire `size` verbes jamais vus ; quand le cycle est fini, complète et recommence."""
    fresh = [v for v in verbs if v["base"] not in seen]
    random.shuffle(fresh)
    batch = fresh[:size]
    if len(batch) < size:
        chosen = {v["base"] for v in batch}
        extra = [v for v in verbs if v["base"] not in chosen]
        random.shuffle(extra)
        batch += extra[: size - len(batch)]
        seen = set()
    return batch, seen | {v["base"] for v in batch}


def revision_voice_text(verbs: Iterable[dict[str, Any]]) -> str:
    return " . ".join(f"{v['base']} {v['past_all'][0]} {v['pp_all'][0]}" for v in verbs)


# ============================================================================
# Base de données : SQLite (défaut) ou PostgreSQL (DATABASE_URL)
# ============================================================================

_SCHEMA = "CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY, data TEXT NOT NULL, updated_at TEXT NOT NULL)"


class SQLBackend:
    """Table `kv(key, data)` : un document JSON par utilisateur (Telegram ou compte web).

    Les mêmes requêtes servent SQLite et PostgreSQL ; seul le marqueur de paramètre change.
    La connexion est rouverte automatiquement (Neon met la base en veille quand elle est inactive).
    """

    def __init__(self, *, url: str = "", path: Path | None = None) -> None:
        if not url and path is None:
            raise ValueError("DATABASE_URL ou DATABASE_PATH requis")
        self.url = url
        self.path = Path(path) if path is not None else None
        self.dialect = "postgres" if url else "sqlite"
        self._ph = "%s" if url else "?"
        self._conn: Any = None
        self._lock = threading.Lock()
        self._run(lambda conn: conn.execute(_SCHEMA))

    def _connect(self) -> Any:
        if self.url:
            import psycopg  # installé via requirements.txt (psycopg[binary])

            return psycopg.connect(self.url, autocommit=True, connect_timeout=10)
        assert self.path is not None
        self.path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(self.path), timeout=30, check_same_thread=False, isolation_level=None)
        conn.execute("PRAGMA journal_mode=WAL")
        return conn

    def _drop(self) -> None:
        conn, self._conn = self._conn, None
        if conn is not None:
            with contextlib.suppress(Exception):
                conn.close()

    def _run(self, operation: Callable[[Any], Any]) -> Any:
        """Exécute `operation(conn)` ; en cas d'erreur, rouvre la connexion et réessaie une fois."""
        with self._lock:
            last: Exception | None = None
            for attempt in (1, 2):
                try:
                    if self._conn is None:
                        self._conn = self._connect()
                    return operation(self._conn)
                except Exception as exc:
                    last = exc
                    self._drop()
                    logger.warning("Base de données : tentative %d/2 échouée (%r)", attempt, exc)
            assert last is not None
            raise last

    def load_all(self) -> list[tuple[str, str]]:
        def op(conn: Any) -> list[tuple[str, str]]:
            return [(str(k), str(d)) for k, d in conn.execute("SELECT key, data FROM kv").fetchall()]

        return self._run(op)

    def upsert_many(self, rows: list[tuple[str, str]]) -> None:
        self.write(rows, [])

    def write(self, rows: list[tuple[str, str]], deletes: list[str]) -> None:
        """Écrit et supprime des profils dans UNE transaction (tout ou rien)."""
        if not rows and not deletes:
            return
        ph = self._ph
        sql = (
            f"INSERT INTO kv (key, data, updated_at) VALUES ({ph}, {ph}, {ph}) "
            "ON CONFLICT (key) DO UPDATE SET data = excluded.data, updated_at = excluded.updated_at"
        )
        del_sql = f"DELETE FROM kv WHERE key = {ph}"
        now = datetime.now(timezone.utc).isoformat()
        params = [(key, data, now) for key, data in rows]
        del_params = [(key,) for key in deletes]

        def op(conn: Any) -> None:
            if self.dialect == "sqlite":
                conn.execute("BEGIN")
                try:
                    if params:
                        conn.executemany(sql, params)
                    if del_params:
                        conn.executemany(del_sql, del_params)
                    conn.execute("COMMIT")
                except BaseException:
                    conn.execute("ROLLBACK")
                    raise
            else:
                with conn.transaction(), conn.cursor() as cur:
                    if params:
                        cur.executemany(sql, params)
                    if del_params:
                        cur.executemany(del_sql, del_params)

        self._run(op)

    def close(self) -> None:
        with self._lock:
            self._drop()


def new_user_record() -> dict[str, Any]:
    return {
        "display_name": "",
        "username": "",
        "seen_rev": {},
        "seen_exam": {},
        "best": 0,
        "total_exams": 0,
        "total_questions": 0,
        "correct_answers": 0,
        "points": 0,
        "last_score": 0,
        "weak": {},
        "week_id": "",  # semaine ISO des week_points (ex. 2026-W51) ; remise à zéro paresseuse
        "week_points": 0,
        "week_days": {},  # points par jour de la semaine en cours : {"0": lundi, ..., "6": dimanche}
        "prev_week": {},  # semaine précédente de l'élève : {"id", "points", "days"} (sert au vainqueur)
        "created_at": datetime.now(timezone.utc).isoformat(),
    }


def _dump(record: dict[str, Any]) -> str:
    return json.dumps(record, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


class Storage:
    """Tous les profils en mémoire, écrits dans la base à chaque `save()` (uniquement ce qui a changé).

    Règle d'or : tout accès se fait depuis la boucle asyncio du bot (le site y envoie ses requêtes),
    il n'y a donc jamais d'accès concurrent aux dictionnaires.
    """

    def __init__(self, backend: SQLBackend, legacy_json: Path | None = None) -> None:
        self.backend = backend
        self.data: dict[str, dict[str, Any]] = {}
        self._logins: dict[str, str] = {}  # pseudo web (minuscules) -> clé du profil
        self._dirty: set[str] = set()
        self._saved: dict[str, str] = {}
        self._save_lock: asyncio.Lock | None = None
        self._load(legacy_json)

    # -- chargement ---------------------------------------------------------
    def _load(self, legacy_json: Path | None) -> None:
        rows = self.backend.load_all()
        for key, text in rows:
            try:
                record = json.loads(text)
            except ValueError:
                logger.error("Profil %s illisible dans la base : ignoré", key)
                continue
            if isinstance(record, dict):
                self.data[key] = record
                self._saved[key] = text
        if not rows and legacy_json is not None:
            self._import_legacy(legacy_json)
        self._rebuild_logins()
        logger.info("Base de données (%s) : %d profils chargés.", self.backend.dialect, len(self.data))

    def _import_legacy(self, path: Path) -> None:
        """Reprend l'ancien user_data.json la toute première fois (base vide)."""
        if not path.exists():
            return
        try:
            content = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(content, dict):
                raise ValueError("la racine du JSON doit être un objet")
        except (OSError, ValueError):
            logger.exception("Ancien fichier de données illisible : %s", path)
            backup = path.with_name(f"{path.name}.corrupt-{int(time.time())}")
            with contextlib.suppress(OSError):
                path.replace(backup)
                logger.error("Ancien fichier conservé sous %s", backup)
            return
        imported = {str(k): v for k, v in content.items() if isinstance(v, dict)}
        self.data.update(imported)
        self.backend.upsert_many([(k, _dump(v)) for k, v in imported.items()])
        self._saved.update({k: _dump(v) for k, v in imported.items()})
        logger.info("Import de %d profils depuis %s", len(imported), path)

    def _rebuild_logins(self) -> None:
        self._logins = {}
        for key, record in self.data.items():
            web = record.get("web")
            if isinstance(web, dict) and web.get("login"):
                self._logins[str(web["login"])] = key

    # -- accès --------------------------------------------------------------
    def user(self, uid: int | str) -> dict[str, Any]:
        key = str(uid)
        record = self.data.get(key)
        if not isinstance(record, dict):
            record = self.data[key] = new_user_record()
        for field_name, default in new_user_record().items():
            record.setdefault(field_name, default)
        self._dirty.add(key)
        return record

    def find_login(self, login: str) -> str | None:
        return self._logins.get(login)

    def create_web_user(self, login: str, display_name: str, password_hash: str) -> str:
        key = "w_" + secrets.token_hex(6)
        while key in self.data:
            key = "w_" + secrets.token_hex(6)
        record = new_user_record()
        record["display_name"] = display_name
        record["web"] = {"login": login, "pw": password_hash}
        self.data[key] = record
        self._logins[login] = key
        self._dirty.add(key)
        return key

    def rename_web_user(self, key: str, login: str, display_name: str) -> bool:
        """Change le pseudo de connexion et le nom affiché. False si le pseudo est pris."""
        if self.find_login(login) not in (None, key):
            return False
        record = self.user(key)
        record["web"]["login"] = login
        record["display_name"] = display_name
        self._rebuild_logins()
        return True

    def set_blocked(self, key: str, blocked: bool) -> None:
        self.user(key)["blocked"] = blocked

    async def delete_user(self, key: str) -> None:
        """Supprime définitivement un profil (mémoire et base)."""
        if self._save_lock is None:
            self._save_lock = asyncio.Lock()
        async with self._save_lock:  # aucune sauvegarde en cours ne doit le recréer
            await asyncio.to_thread(self.backend.write, [], [key])
            self.data.pop(key, None)
            self._dirty.discard(key)
            self._saved.pop(key, None)
            self._rebuild_logins()

    def learners(self) -> int:
        return sum(1 for r in self.data.values() if isinstance(r, dict) and int(r.get("total_exams", 0) or 0) > 0)

    # -- écriture -----------------------------------------------------------
    def _pending(self) -> list[tuple[str, str]]:
        batch: list[tuple[str, str]] = []
        for key in list(self._dirty):
            record = self.data.get(key)
            if record is None:
                continue
            text = _dump(record)
            if self._saved.get(key) != text:
                batch.append((key, text))
        return batch

    async def save(self) -> None:
        if self._save_lock is None:
            self._save_lock = asyncio.Lock()
        async with self._save_lock:
            batch = self._pending()
            self._dirty.clear()
            if not batch:
                return
            try:
                await asyncio.to_thread(self.backend.upsert_many, batch)
            except Exception:
                self._dirty.update(key for key, _ in batch)
                raise
            self._saved.update(batch)

    async def commit_merge(self, keep_key: str, drop_key: str) -> None:
        """Écrit le profil conservé et supprime l'autre, en une seule transaction."""
        record = self.data[keep_key]
        text = _dump(record)
        self.data.pop(drop_key, None)
        self._dirty.discard(drop_key)
        self._saved.pop(drop_key, None)
        self._rebuild_logins()
        await asyncio.to_thread(self.backend.write, [(keep_key, text)], [drop_key])
        self._saved[keep_key] = text
        self._dirty.discard(keep_key)

    def flush(self) -> None:
        """Écriture synchrone (arrêt du programme)."""
        batch = self._pending()
        self._dirty.clear()
        if batch:
            self.backend.upsert_many(batch)
            self._saved.update(batch)


storage: Storage | None = None
_UNSET: Any = object()


def init_storage(*, url: Any = _UNSET, path: Any = _UNSET, legacy: Any = _UNSET) -> Storage:
    """Ouvre la base. À appeler une seule fois au démarrage (le bot et le site la partagent)."""
    global storage
    backend = SQLBackend(
        url=DATABASE_URL if url is _UNSET else (url or ""),
        path=DATABASE_PATH if path is _UNSET else path,
    )
    storage = Storage(backend, legacy_json=LEGACY_JSON_PATH if legacy is _UNSET else legacy)
    return storage


def db() -> Storage:
    assert storage is not None, "init_storage() n'a pas été appelé"
    return storage


# ============================================================================
# Semaine, points hebdomadaires, classements, statistiques
# ============================================================================

DAY_ABBR = ("Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim")


def _iso_week(moment: datetime) -> str:
    year, week, _ = moment.isocalendar()
    return f"{year}-W{week:02d}"


def current_week() -> str:
    """Semaine ISO en UTC : elle change le lundi à 00h00 UTC."""
    return _iso_week(datetime.now(timezone.utc))


def previous_week() -> str:
    return _iso_week(datetime.now(timezone.utc) - timedelta(days=7))


def today_weekday() -> int:
    """0 = lundi ... 6 = dimanche (UTC)."""
    return datetime.now(timezone.utc).weekday()


def weekly_points(user: dict[str, Any]) -> int:
    return int(user["week_points"]) if user["week_id"] == current_week() else 0


def add_weekly_points(user: dict[str, Any], points: int) -> None:
    """Crédite la semaine en cours. Seul le compteur hebdomadaire repart de zéro : les statistiques
    générales ne bougent jamais. La semaine qui se termine est conservée dans `prev_week`."""
    week = current_week()
    if user["week_id"] != week:
        if user["week_id"] and int(user["week_points"]) > 0:
            user["prev_week"] = {
                "id": user["week_id"],
                "points": int(user["week_points"]),
                "days": dict(user["week_days"]),
            }
        user["week_id"] = week
        user["week_points"] = 0
        user["week_days"] = {}
    user["week_points"] += points
    day = str(today_weekday())
    user["week_days"][day] = int(user["week_days"].get(day, 0)) + points


def days_until_monday() -> int:
    return 7 - today_weekday()


def day_line(days: dict[str, Any]) -> str:
    return " · ".join(f"{name} {int(days.get(str(i), 0)) or '–'}" for i, name in enumerate(DAY_ABBR))


def display_name_of(record: dict[str, Any]) -> str:
    return str(record.get("display_name") or record.get("username") or "Apprenant")


def last_week_winner() -> tuple[str, int] | None:
    """Meilleur score de la semaine dernière (en cas d'égalité : le plus de points au total)."""
    target = previous_week()
    best: tuple[tuple[int, int], str, int] | None = None
    for record in list(db().data.values()):
        if not isinstance(record, dict) or record.get("blocked"):
            continue
        if record.get("week_id") == target:
            points = int(record.get("week_points", 0) or 0)
        elif (record.get("prev_week") or {}).get("id") == target:
            points = int(record["prev_week"].get("points", 0) or 0)
        else:
            continue
        if points <= 0:
            continue
        key = (points, int(record.get("points", 0) or 0))
        if best is None or key > best[0]:
            best = (key, display_name_of(record), points)
    return (best[1], best[2]) if best else None


@dataclass(frozen=True)
class RankRow:
    key: str
    name: str
    points: int  # points du classement affiché (généraux ou de la semaine)
    total: int
    best: int
    days: dict[str, int] = field(default_factory=dict)


def leaderboard_rows(weekly: bool = False) -> list[RankRow]:
    """Top `LEADERBOARD_SIZE` du classement général (jamais remis à zéro) ou de la semaine."""
    week = current_week()
    rows: list[RankRow] = []
    for key, record in list(db().data.items()):
        if not isinstance(record, dict) or record.get("blocked"):
            continue
        total = int(record.get("points", 0) or 0)
        if weekly:
            current = record.get("week_id") == week
            points = int(record.get("week_points", 0) or 0) if current else 0
            days = dict(record.get("week_days") or {}) if current else {}
        else:
            points, days = total, {}
        if points > 0:
            rows.append(RankRow(key, display_name_of(record), points, total, int(record.get("best", 0) or 0), days))
    rows.sort(key=lambda r: (-r.points, -r.total, -r.best, r.name.lower()))
    return rows[:LEADERBOARD_SIZE]


def user_stats(user: dict[str, Any]) -> dict[str, Any]:
    total = int(user["total_questions"])
    correct = int(user["correct_answers"])
    return {
        "best": int(user["best"]),
        "last_score": int(user["last_score"]),
        "exams": int(user["total_exams"]),
        "correct": correct,
        "total": total,
        "accuracy": round(correct / total * 100) if total else 0,
        "points": int(user["points"]),
        "week_points": weekly_points(user),
        "week_days": dict(user["week_days"]) if user["week_id"] == current_week() else {},
        "weak": len(user["weak"]),
    }


# ============================================================================
# Révision et examens (mêmes règles pour Telegram et pour le site)
# ============================================================================


async def record_result(user_key: str | int, verb: dict[str, Any], correct: bool) -> None:
    """Une erreur (ou un « Passer ») rend le verbe difficile ; il en sort après 2 bonnes réponses."""
    weak = db().user(user_key)["weak"]
    base = verb["base"]
    if correct:
        if base not in weak:
            return
        weak[base] -= 1
        if weak[base] <= 0:
            del weak[base]
    else:
        weak[base] = min(weak.get(base, 0) + WEAK_MISS, WEAK_MAX)
    await db().save()


async def revision_batch(user_key: str | int | None, group_key: str) -> list[dict[str, Any]] | None:
    """10 verbes à réviser. Visiteur sans compte (`user_key` None) : tirage libre, rien n'est enregistré.
    Retourne None si le groupe « difficiles » est vide."""
    if user_key is None:
        if group_key == HARD_GROUP:
            return None
        verbs = verbs_for(group_key)
        return random.sample(verbs, min(REVISION_SIZE, len(verbs)))
    user = db().user(user_key)
    if group_key == HARD_GROUP:
        return hard_verbs(user, REVISION_SIZE) or None
    seen = set(user["seen_rev"].get(group_key, []))
    batch, seen = draw_cycle(verbs_for(group_key), seen, REVISION_SIZE)
    user["seen_rev"][group_key] = sorted(seen)
    await db().save()
    return batch


@dataclass
class ExamSession:
    pool: list[dict[str, Any]]
    index: int = 0
    score: int = 0
    mode: str = "base"  # forme donnée à l'élève : "base", "past", "pp" ou "fr" (traduction)
    practice: bool = False  # entraînement sur les verbes difficiles : ni points ni record

    @property
    def total(self) -> int:
        return len(self.pool)

    @property
    def current(self) -> dict[str, Any]:
        return self.pool[self.index]

    @property
    def finished(self) -> bool:
        return self.index >= self.total

    def pick_mode(self) -> str:
        """Tire la forme donnée pour la question courante (à appeler une fois par question)."""
        self.mode = random.choice(FORMS)
        return self.mode


FORMS = ("base", "past", "pp", "fr")  # la réponse attendue : les trois autres, dans cet ordre


def shown_word(verb: dict[str, Any], mode: str) -> str:
    if mode == "past":
        return verb["past_all"][0]
    if mode == "pp":
        return verb["pp_all"][0]
    return first_fr(verb) if mode == "fr" else verb["base"]


def expected_text(verb: dict[str, Any]) -> str:
    return f"{verb['base']} — {fmt_past(verb)} — {fmt_pp(verb)} — {verb['fr']}"


def _form_ok(verb: dict[str, Any], form: str, answer: str) -> bool:
    if form == "base":
        return normalize(answer) == normalize(verb["base"])
    if form == "fr":
        return matches(answer, [verb["fr"], *verb.get("alt_fr", [])])
    return matches(answer, verb[form + "_all"])


def grade(session: ExamSession, parts: list[str]) -> tuple[bool, str]:
    """Retourne (réponse correcte ?, texte de la réponse attendue)."""
    verb, mode = session.current, session.mode
    asked = [form for form in FORMS if form != mode]
    # Plusieurs verbes peuvent afficher le même mot (voler, faire, dire...) : chacun est accepté.
    word = normalize(shown_word(verb, mode))
    candidates = [verb] + [v for v in VERBS if v is not verb and normalize(shown_word(v, mode)) == word]
    ok = len(parts) == 3 and any(all(_form_ok(v, f, p) for f, p in zip(asked, parts)) for v in candidates)
    return ok, "  ou  ".join(expected_text(v) for v in candidates)


def exam_voice(session: ExamSession) -> tuple[str, str | None]:
    """(texte, voix) à lire pour la question courante : uniquement le mot affiché, jamais la réponse."""
    voice = TTS_VOICE_FR if session.mode == "fr" else None
    return shown_word(session.current, session.mode), voice


async def start_session(user_key: str | int, group_key: str) -> ExamSession | None:
    """Prépare un examen (ou un entraînement pour HARD). None si aucun verbe difficile."""
    user = db().user(user_key)
    practice = group_key == HARD_GROUP
    if practice:
        pool = hard_verbs(user, QUIZ_SIZE)
        if not pool:
            return None
    else:
        seen = set(user["seen_exam"].get(group_key, []))
        pool, seen = draw_cycle(verbs_for(group_key), seen, QUIZ_SIZE)
        user["seen_exam"][group_key] = sorted(seen)
        await db().save()
    return ExamSession(pool=pool, practice=practice)


async def submit_answer(user_key: str | int, session: ExamSession, parts: list[str]) -> tuple[bool, str]:
    correct, expected = grade(session, parts)
    await record_result(user_key, session.current, correct)
    if correct:
        session.score += 1
    session.index += 1
    return correct, expected


async def skip_question(user_key: str | int, session: ExamSession) -> str:
    _, expected = grade(session, [])
    await record_result(user_key, session.current, False)
    session.index += 1
    return expected


@dataclass(frozen=True)
class ExamOutcome:
    practice: bool
    score: int
    total: int
    mark: int = 0
    points: int = 0
    new_record: bool = False
    best: int = 0
    weak_left: int = 0


async def complete_exam(user_key: str | int, session: ExamSession) -> ExamOutcome:
    """Clôture l'examen : note sur 20, points, record. L'entraînement ne compte pour rien."""
    user = db().user(user_key)
    total = session.total
    if session.practice:
        return ExamOutcome(True, session.score, total, weak_left=len(user["weak"]))
    mark = int(session.score * 20 / total + 0.5) if total else 0
    points = session.score * POINTS_PER_ANSWER
    user["total_exams"] += 1
    user["last_score"] = mark
    user["total_questions"] += total
    user["correct_answers"] += session.score
    user["points"] += points
    add_weekly_points(user, points)
    new_record = mark > int(user["best"])
    if new_record:
        user["best"] = mark
    await db().save()
    return ExamOutcome(False, session.score, total, mark, points, new_record, int(user["best"]), len(user["weak"]))


# ============================================================================
# Liaison compte Telegram <-> compte du site
# ============================================================================

LINK_CODE_TTL = 600  # secondes
LINK_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # sans 0/O/1/I
_link_codes: dict[str, tuple[str, float]] = {}  # code -> (clé Telegram, expiration)


def normalize_link_code(raw: str) -> str:
    return "".join(ch for ch in raw.upper() if ch.isalnum())


def format_link_code(code: str) -> str:
    return f"{code[:4]}-{code[4:]}"


def new_link_code(tg_key: str | int) -> str | None:
    """Code à saisir sur le site (valable 10 min). None si le profil Telegram est déjà lié à un compte du site."""
    key = str(tg_key)
    record = db().user(key)
    if record.get("web"):
        return None
    now = time.monotonic()
    for code in [c for c, (k, exp) in _link_codes.items() if exp < now or k == key]:
        del _link_codes[code]
    while True:
        code = "".join(secrets.choice(LINK_ALPHABET) for _ in range(8))
        if code not in _link_codes:
            break
    _link_codes[code] = (key, now + LINK_CODE_TTL)
    return code


def merge_records(tg: dict[str, Any], web: dict[str, Any]) -> dict[str, Any]:
    """Fusionne le profil du site dans le profil Telegram (rien ne se perd, aucun point n'est compté deux fois)."""
    merged = dict(tg)
    for name in ("points", "total_exams", "total_questions", "correct_answers"):
        merged[name] = int(tg.get(name, 0) or 0) + int(web.get(name, 0) or 0)
    merged["best"] = max(int(tg.get("best", 0) or 0), int(web.get("best", 0) or 0))
    if not int(tg.get("total_exams", 0) or 0):
        merged["last_score"] = int(web.get("last_score", 0) or 0)
    weak = dict(tg.get("weak") or {})
    for base, level in (web.get("weak") or {}).items():
        weak[base] = max(int(weak.get(base, 0)), int(level))
    merged["weak"] = weak
    for field_name in ("seen_rev", "seen_exam"):
        seen = {k: set(v) for k, v in (tg.get(field_name) or {}).items()}
        for group, bases in (web.get(field_name) or {}).items():
            seen.setdefault(group, set()).update(bases)
        merged[field_name] = {k: sorted(v) for k, v in seen.items()}

    week = current_week()
    current = [r for r in (tg, web) if r.get("week_id") == week]
    if current:
        days: dict[str, int] = {}
        for r in current:
            for d, pts in (r.get("week_days") or {}).items():
                days[d] = days.get(d, 0) + int(pts)
        merged.update(week_id=week, week_points=sum(int(r.get("week_points", 0) or 0) for r in current), week_days=days)
    prevs = [p for p in (tg.get("prev_week"), web.get("prev_week")) if isinstance(p, dict) and p.get("id")]
    if prevs:
        target = previous_week()
        same = [p for p in prevs if p["id"] == target]
        if len(same) == 2:
            days = {}
            for p in same:
                for d, pts in (p.get("days") or {}).items():
                    days[d] = days.get(d, 0) + int(pts)
            merged["prev_week"] = {"id": target, "points": sum(int(p.get("points", 0)) for p in same), "days": days}
        else:
            merged["prev_week"] = same[0] if same else prevs[0]
    merged["display_name"] = tg.get("display_name") or web.get("display_name") or ""
    merged["web"] = web["web"]
    merged["created_at"] = min(str(tg.get("created_at") or ""), str(web.get("created_at") or "")) or tg.get("created_at")
    return merged


async def link_accounts(web_key: str, raw_code: str) -> tuple[str | None, str]:
    """Relie le compte du site `web_key` au profil Telegram désigné par le code.
    Retourne (clé du profil conservé, "") ou (None, message d'erreur)."""
    store = db()
    code = normalize_link_code(raw_code)
    entry = _link_codes.get(code)
    if not web_key.startswith("w_") or web_key not in store.data:
        return None, "Ce compte du site est déjà lié à Telegram."
    if entry is None or entry[1] < time.monotonic():
        _link_codes.pop(code, None)
        return None, "Code invalide ou expiré. Tape /lier dans le bot pour en obtenir un nouveau."
    tg_key = entry[0]
    tg_record = store.data.get(tg_key)
    if not isinstance(tg_record, dict) or tg_record.get("web"):
        _link_codes.pop(code, None)
        return None, "Ce profil Telegram est déjà lié à un compte du site."
    del _link_codes[code]
    web_record = store.data[web_key]
    store.data[tg_key] = merge_records(tg_record, web_record)
    try:
        await store.commit_merge(tg_key, web_key)
    except Exception:
        # La base n'a rien enregistré (transaction annulée) : on remet la mémoire comme avant.
        store.data[tg_key], store.data[web_key] = tg_record, web_record
        store._rebuild_logins()
        store._dirty.update((tg_key, web_key))
        raise
    return tg_key, ""


# ============================================================================
# Mot de passe oublié : par Telegram (code à usage unique) ou par l'administrateur
# ============================================================================

RESET_CODE_TTL = 600
_reset_codes: dict[str, tuple[str, float]] = {}  # code -> (clé du profil, expiration)
TEMP_PASSWORD_ALPHABET = "abcdefghjkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def new_reset_code(tg_key: str | int) -> tuple[str, str] | None:
    """(code, pseudo de connexion) pour un profil lié à un compte du site, sinon None."""
    key = str(tg_key)
    record = db().data.get(key)
    web = record.get("web") if isinstance(record, dict) else None
    if not isinstance(web, dict) or not web.get("login"):
        return None
    now = time.monotonic()
    for code in [c for c, (k, exp) in _reset_codes.items() if exp < now or k == key]:
        del _reset_codes[code]
    while True:
        code = "".join(secrets.choice(LINK_ALPHABET) for _ in range(8))
        if code not in _reset_codes:
            break
    _reset_codes[code] = (key, now + RESET_CODE_TTL)
    return code, str(web["login"])


def check_reset_code(login: str, raw_code: str) -> str | None:
    """Clé du profil si le code est valide pour ce pseudo (sans le consommer), sinon None."""
    key = db().find_login(login)
    entry = _reset_codes.get(normalize_link_code(raw_code))
    if key is None or entry is None or entry[0] != key or entry[1] < time.monotonic():
        return None
    return key


def consume_reset_code(raw_code: str) -> None:
    _reset_codes.pop(normalize_link_code(raw_code), None)


async def set_web_password(key: str, pw_hash: str) -> int:
    """Remplace le mot de passe et invalide toutes les sessions ouvertes. Retourne la nouvelle version."""
    record = db().user(key)
    web = record["web"]
    web["pw"] = pw_hash
    web["v"] = int(web.get("v", 0)) + 1
    await db().save()
    return int(web["v"])


def temp_password() -> str:
    return "".join(secrets.choice(TEMP_PASSWORD_ALPHABET) for _ in range(10))


# ============================================================================
# Voix (Edge-TTS)
# ============================================================================


class VoiceUnavailable(Exception):
    """Le service de synthèse vocale n'a pas pu produire d'audio."""


_tts_cache: OrderedDict[tuple[str, bool, str], bytes] = OrderedDict()


def prepare_tts_text(text: str, slow: bool) -> str:
    text = " ".join(text.replace("(", " ").replace(")", " ").split())
    if slow:
        words = [w for w in re.split(r"[\s,;.\-–—]+", text) if w]
        text = " ... ".join(words)
    return text[:TTS_MAX_CHARS].strip()


async def _stream_tts(text: str, slow: bool, voice: str) -> bytes:
    communicate = edge_tts.Communicate(text, voice, rate="-35%" if slow else "-5%")
    audio = bytearray()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio.extend(chunk["data"])
    return bytes(audio)


async def synthesize(text: str, slow: bool = False, voice: str | None = None) -> bytes:
    """Retourne le MP3 du texte (avec cache mémoire, timeout et nouvelle tentative)."""
    spoken = prepare_tts_text(text, slow)
    if not spoken:
        raise VoiceUnavailable("texte vide")

    voice = voice or TTS_VOICE
    key = (spoken, slow, voice)
    cached = _tts_cache.get(key)
    if cached is not None:
        _tts_cache.move_to_end(key)
        return cached

    last_error: BaseException | None = None
    for attempt in range(1, TTS_RETRIES + 1):
        try:
            audio = await asyncio.wait_for(_stream_tts(spoken, slow, voice), timeout=TTS_TIMEOUT)
            if audio:
                _tts_cache[key] = audio
                while len(_tts_cache) > TTS_CACHE_SIZE:
                    _tts_cache.popitem(last=False)
                return audio
            last_error = RuntimeError("audio vide")
        except Exception as exc:  # timeout, réseau, WebSocket refusé par Microsoft...
            last_error = exc
        logger.warning("TTS tentative %d/%d échouée : %r", attempt, TTS_RETRIES, last_error)
        if attempt < TTS_RETRIES:
            await asyncio.sleep(attempt)
    raise VoiceUnavailable(repr(last_error)) from last_error