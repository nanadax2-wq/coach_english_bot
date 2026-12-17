"""
Coach English PRO MAX V6.4
Bot Telegram d'apprentissage des verbes irréguliers anglais.

Fonctionnalités : révision par groupes, examens notés sur 20, statistiques,
classement, prononciation (Edge-TTS) en vitesse normale et lente.

Variables d'environnement :
    BOT_TOKEN   (obligatoire)  token fourni par @BotFather
    DATA_FILE   (optionnel)    fichier de données, défaut : user_data.json
    LOG_LEVEL   (optionnel)    niveau de logs, défaut : INFO
    PORT        (optionnel)    port du serveur de santé (Render), défaut : 10000
    TTS_VOICE   (optionnel)    voix Edge-TTS, défaut : en-US-AriaNeural
"""

from __future__ import annotations

import asyncio
import contextlib
import html
import json
import logging
import os
import random
import re
import tempfile
import threading
import time
import unicodedata
from collections import OrderedDict
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
from typing import Any

try:  # .env facultatif : en production (Render) les variables viennent de l'hébergeur
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

import edge_tts
from telegram import (
    BotCommand,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    Update,
)
from telegram.constants import ChatAction, ParseMode
from telegram.error import BadRequest, TelegramError
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# ============================================================================
# Configuration
# ============================================================================

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
)
# httpx journalise chaque URL d'appel, qui contient le token du bot : on la coupe.
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)
logger = logging.getLogger("coach_english")

TOKEN = os.getenv("BOT_TOKEN", "").strip()
DATA_FILE = Path(os.getenv("DATA_FILE", "user_data.json"))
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
VOICE_COOLDOWN = 2.0  # secondes entre deux demandes vocales d'un même utilisateur
VOICE_COMMAND_MAX = 120

# ============================================================================
# Verbes : base, prétérit, participe passé, traduction, groupe (1 à 5)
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


# ============================================================================
# Utilitaires de texte
# ============================================================================

_PARENTHESES = re.compile(r"\s*\([^)]*\)")
_CONTROL_CHARS = re.compile(r"[\x00-\x1f\x7f]")


def esc(value: object) -> str:
    """Échappe un texte pour le mode HTML de Telegram."""
    return html.escape(str(value), quote=False)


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


# ============================================================================
# Stockage des données utilisateurs
# ============================================================================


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


class Storage:
    """Base JSON : lecture au démarrage, écriture atomique sans bloquer la boucle asyncio."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._io_lock = threading.Lock()
        self._save_lock: asyncio.Lock | None = None
        self.data: dict[str, Any] = self._load()

    def _load(self) -> dict[str, Any]:
        if not self.path.exists():
            return {}
        try:
            content = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(content, dict):
                raise ValueError("la racine du JSON doit être un objet")
            return content
        except (OSError, ValueError):
            logger.exception("Fichier de données illisible : %s", self.path)
            backup = self.path.with_name(f"{self.path.name}.corrupt-{int(time.time())}")
            with contextlib.suppress(OSError):
                self.path.replace(backup)
                logger.error("Ancien fichier conservé sous %s", backup)
            return {}

    def user(self, uid: int | str) -> dict[str, Any]:
        key = str(uid)
        record = self.data.get(key)
        if not isinstance(record, dict):
            record = self.data[key] = new_user_record()
        for field_name, default in new_user_record().items():
            record.setdefault(field_name, default)
        return record

    async def save(self) -> None:
        if self._save_lock is None:
            self._save_lock = asyncio.Lock()
        async with self._save_lock:
            payload = json.dumps(self.data, ensure_ascii=False, indent=2)
            await asyncio.to_thread(self._write, payload)

    def _write(self, payload: str) -> None:
        with self._io_lock:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            fd, tmp = tempfile.mkstemp(prefix=".user_", suffix=".tmp", dir=self.path.parent)
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as stream:
                    stream.write(payload)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(tmp, self.path)
            except BaseException:
                with contextlib.suppress(OSError):
                    os.unlink(tmp)
                raise


storage = Storage(DATA_FILE)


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


def last_week_winner() -> tuple[str, int] | None:
    """Meilleur score de la semaine dernière (en cas d'égalité : le plus de points au total)."""
    target = previous_week()
    best: tuple[tuple[int, int], str, int] | None = None
    for record in list(storage.data.values()):
        if not isinstance(record, dict):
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
            best = (key, record.get("display_name") or record.get("username") or "Apprenant", points)
    return (best[1], best[2]) if best else None


async def record_result(user_id: int, verb: dict[str, Any], correct: bool) -> None:
    """Une erreur (ou un « Passer ») rend le verbe difficile ; il en sort après 2 bonnes réponses."""
    weak = storage.user(user_id)["weak"]
    base = verb["base"]
    if correct:
        if base not in weak:
            return
        weak[base] -= 1
        if weak[base] <= 0:
            del weak[base]
    else:
        weak[base] = min(weak.get(base, 0) + WEAK_MISS, WEAK_MAX)
    await storage.save()


async def touch_user(tg_user: Any) -> dict[str, Any]:
    """Crée / met à jour le profil de l'utilisateur Telegram."""
    user = storage.user(tg_user.id)
    changed = False
    username = tg_user.username or ""
    if user["username"] != username:
        user["username"] = username
        changed = True
    if not user["display_name"]:
        user["display_name"] = (tg_user.first_name or "Apprenant")[:MAX_NAME_LENGTH]
        changed = True
    if changed:
        await storage.save()
    return user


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


async def send_voice(
    message: Message,
    context: ContextTypes.DEFAULT_TYPE,
    text: str,
    slow: bool = False,
    voice: str | None = None,
) -> None:
    now = time.monotonic()
    last = context.user_data.get("last_voice")
    if last is not None and now - last < VOICE_COOLDOWN:
        await message.reply_text("⏳ Un instant, laisse-moi finir l'audio précédent.")
        return
    context.user_data["last_voice"] = now

    try:
        with contextlib.suppress(TelegramError):
            await message.chat.send_action(ChatAction.RECORD_VOICE)
        audio = await synthesize(text, slow, voice)
        await message.reply_audio(
            audio=BytesIO(audio),
            filename="prononciation.mp3",
            title="Prononciation",
            performer="Coach English",
        )
    except Exception:
        logger.exception("Envoi vocal impossible | texte=%r", text)
        await message.reply_text("⚠️ Impossible d'envoyer la voix pour le moment. Réessaie dans une minute.")


# ============================================================================
# Claviers et messages
# ============================================================================

HELP_TEXT = (
    "❓ <b>AIDE / HELP</b>\n\n"
    "/start — menu principal\n"
    "/stats — tes statistiques\n"
    "/leaderboard — classement (général et de la semaine)\n"
    "🎯 Menu → Verbes difficiles : les verbes ratés ou passés en examen\n"
    "/name TonPseudo — modifier ton nom public\n"
    "/voix go went gone — écouter une prononciation\n"
    "/cancel — annuler l'examen en cours\n"
    "/help — cette aide\n\n"
    "<b>Format des réponses en examen</b>\n"
    "Si le bot affiche <b>GO</b> : <code>went - gone - aller</code>\n"
    "Si le bot affiche <b>ALLER</b> : <code>go - went - gone</code>\n\n"
    "Envoie 1, 2, 3, 4 ou 5 pour ouvrir directement une fiche de révision.\n"
    "Pendant un examen : 🔊 pour écouter, ⏭️ pour passer une question."
)

WELCOME_TEXT = (
    "👋 <b>Bienvenue dans Coach English PRO MAX !</b>\n\n"
    "Ton coach bilingue pour maîtriser les verbes irréguliers.\n\n"
    "📚 <b>Révision</b> : apprendre par groupes\n"
    "📝 <b>Examen</b> : tester ton niveau, note sur 20\n"
    "🎯 <b>Verbes difficiles</b> : retravailler tes erreurs\n"
    "📊 <b>Statistiques</b> : suivre tes progrès\n"
    "🏆 <b>Classement</b> : général et de la semaine\n"
    "🔊 <b>Voix</b> : écouter la prononciation de chaque verbe\n\n"
    "Choose an option below and let's learn!"
)


def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("📚 Révision / Revision", callback_data="revision")],
            [InlineKeyboardButton("📝 Examen / Exam", callback_data="examen")],
            [InlineKeyboardButton("🎯 Verbes difficiles / Hard verbs", callback_data="hard")],
            [InlineKeyboardButton("📊 Mes statistiques / My stats", callback_data="stats")],
            [InlineKeyboardButton("🏆 Classement / Leaderboard", callback_data="leaderboard")],
            [InlineKeyboardButton("❓ Aide / Help", callback_data="help")],
        ]
    )


def group_keyboard(prefix: str) -> InlineKeyboardMarkup:
    rows = [[InlineKeyboardButton(name, callback_data=f"{prefix}:{key}")] for key, name in GROUP_NAMES.items()]
    rows.append([InlineKeyboardButton("🎲 Tous les verbes / All verbs", callback_data=f"{prefix}:{ALL_GROUPS}")])
    rows.append([InlineKeyboardButton("🏠 Menu principal", callback_data="home")])
    return InlineKeyboardMarkup(rows)


def back_keyboard(destination: str = "home") -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Retour", callback_data=destination)]])


def hard_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("📚 Réviser mes verbes difficiles", callback_data=f"rev:{HARD_GROUP}")],
            [InlineKeyboardButton("📝 M'entraîner (sans points)", callback_data=f"exam:{HARD_GROUP}")],
            [InlineKeyboardButton("🏠 Menu principal", callback_data="home")],
        ]
    )


def revision_keyboard(group_key: str) -> InlineKeyboardMarkup:
    hard = group_key == HARD_GROUP
    rows = [
        [InlineKeyboardButton("🔊 Écouter ces verbes", callback_data="say:rev:0")],
        [InlineKeyboardButton("🐢 Écouter lentement", callback_data="say:rev:1")],
    ]
    if not hard:
        rows.append([InlineKeyboardButton("🔁 10 autres verbes", callback_data=f"rev:{group_key}")])
    rows.append([InlineKeyboardButton("🔙 Retour", callback_data="hard" if hard else "revision")])
    return InlineKeyboardMarkup(rows)


def question_keyboard(question_index: int) -> InlineKeyboardMarkup:
    """Le numéro de question est dans le callback : un vieux bouton ne touche pas la question suivante."""
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🔊 Écouter", callback_data=f"say:exam:0:{question_index}")],
            [InlineKeyboardButton("🐢 Écouter lentement", callback_data=f"say:exam:1:{question_index}")],
            [InlineKeyboardButton("⏭️ Passer / Next", callback_data=f"skip:{question_index}")],
        ]
    )


def end_exam_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🔄 Nouvel examen", callback_data="examen")],
            [InlineKeyboardButton("🏆 Classement", callback_data="leaderboard")],
            [InlineKeyboardButton("🏠 Menu principal", callback_data="home")],
        ]
    )


async def send(message: Message, text: str, **kwargs: Any) -> Message:
    kwargs.setdefault("parse_mode", ParseMode.HTML)
    return await message.reply_text(text, **kwargs)


async def safe_edit(query: Any, text: str, **kwargs: Any) -> None:
    kwargs.setdefault("parse_mode", ParseMode.HTML)
    try:
        await query.edit_message_text(text, **kwargs)
    except BadRequest as exc:
        if "message is not modified" not in str(exc).lower():
            raise


def render_stats(user: dict[str, Any]) -> str:
    total = int(user["total_questions"])
    correct = int(user["correct_answers"])
    accuracy = round(correct / total * 100) if total else 0
    return (
        "📊 <b>TES STATISTIQUES</b>\n\n"
        f"🏆 Meilleure note : <b>{user['best']}/20</b>\n"
        f"📌 Dernière note : <b>{user['last_score']}/20</b>\n"
        f"📝 Examens : <b>{user['total_exams']}</b>\n"
        f"✅ Bonnes réponses : <b>{correct}/{total}</b>\n"
        f"🎯 Précision : <b>{accuracy}%</b>\n"
        f"⭐ Points : <b>{user['points']}</b>\n"
        f"📅 Points cette semaine : <b>{weekly_points(user)}</b>\n"
        f"🧩 Verbes difficiles : <b>{len(user['weak'])}</b>"
    )


def leaderboard_keyboard(weekly: bool) -> InlineKeyboardMarkup:
    switch = (
        InlineKeyboardButton("🏆 Classement général", callback_data="leaderboard:all")
        if weekly
        else InlineKeyboardButton("📅 Classement de la semaine", callback_data="leaderboard:week")
    )
    return InlineKeyboardMarkup([[switch], [InlineKeyboardButton("🏠 Menu principal", callback_data="home")]])


async def send_leaderboard(message: Message, weekly: bool = False, query: Any = None) -> None:
    """Classement général (jamais remis à zéro) ou de la semaine. `query` : modifie le message au lieu d'en envoyer un."""
    week = current_week()
    ranked: list[tuple[int, int, int, str, dict[str, Any]]] = []
    for record in list(storage.data.values()):
        if not isinstance(record, dict):
            continue
        if weekly:
            current = record.get("week_id") == week
            points = int(record.get("week_points", 0) or 0) if current else 0
            days = record.get("week_days") or {} if current else {}
        else:
            points = int(record.get("points", 0) or 0)
            days = {}
        if points > 0:
            name = record.get("display_name") or record.get("username") or "Apprenant"
            ranked.append((points, int(record.get("points", 0) or 0), int(record.get("best", 0)), name, days))

    lines: list[str] = []
    if weekly:
        winner = last_week_winner()
        if winner:
            lines += [f"🏅 Vainqueur de la semaine dernière : <b>{esc(winner[0])}</b> — {winner[1]} pts", ""]

    if not ranked:
        lines.append(
            "📅 Personne n'a encore marqué de points cette semaine. Termine un examen pour ouvrir le classement !"
            if weekly
            else "🏆 Le classement est encore vide. Termine un examen pour gagner des points !"
        )
    else:
        ranked.sort(key=lambda row: row[:3], reverse=True)
        medals = ["🥇", "🥈", "🥉"]
        lines.append("📅 <b>CLASSEMENT DE LA SEMAINE</b>\n" if weekly else "🏆 <b>TOP DES APPRENANTS</b>\n")
        for idx, (points, _total, best, name, days) in enumerate(ranked[:LEADERBOARD_SIZE]):
            rank = medals[idx] if idx < len(medals) else f"{idx + 1}."
            if weekly:
                lines.append(f"{rank} <b>{esc(name)}</b> — {points} pts cette semaine")
                lines.append(f"      <i>{day_line(days)}</i>")
            else:
                lines.append(f"{rank} <b>{esc(name)}</b> — {points} pts | record {best}/20")
        if weekly:
            remaining = days_until_monday()
            lines.append(
                f"\n🔄 Nouvelle semaine dans {remaining} jour{'s' if remaining > 1 else ''} (lundi, 00h UTC)."
                "\n📌 Tes statistiques générales ne sont jamais remises à zéro."
            )
        else:
            lines.append(f"\n⭐ {POINTS_PER_ANSWER} points par bonne réponse.")

    text = "\n".join(lines)
    markup = leaderboard_keyboard(weekly)
    if query is not None:
        await safe_edit(query, text, reply_markup=markup)
    else:
        await send(message, text, reply_markup=markup)


# ============================================================================
# Révision
# ============================================================================


async def send_revision(
    message: Message, user_id: int, group_key: str, context: ContextTypes.DEFAULT_TYPE
) -> None:
    user = storage.user(user_id)
    if group_key == HARD_GROUP:
        batch = hard_verbs(user, REVISION_SIZE)
        if not batch:
            await send(message, "🎯 Tu n'as aucun verbe difficile pour le moment. Bravo !", reply_markup=back_keyboard())
            return
        title = "🎯 Mes verbes difficiles"
    else:
        seen = set(user["seen_rev"].get(group_key, []))
        batch, seen = draw_cycle(verbs_for(group_key), seen, REVISION_SIZE)
        user["seen_rev"][group_key] = sorted(seen)
        await storage.save()
        title = "Tous les verbes" if group_key == ALL_GROUPS else GROUP_NAMES[group_key]
    lines = [f"📚 <b>{esc(title)}</b>", "", "Base — Past — Past participle — Français", ""]
    for verb in batch:
        lines.append(
            f"• <b>{esc(verb['base'])}</b> — {esc(fmt_past(verb))} — {esc(fmt_pp(verb))} — {esc(verb['fr'])}"
        )
    if group_key == HARD_GROUP:
        lines += ["", "👉 Un verbe quitte cette liste après 2 bonnes réponses en examen ou en entraînement."]
    else:
        lines += ["", "👉 Appuie sur « 10 autres verbes » pour continuer."]

    context.user_data["last_batch"] = " . ".join(
        f"{v['base']} {v['past_all'][0]} {v['pp_all'][0]}" for v in batch
    )
    await send(message, "\n".join(lines), reply_markup=revision_keyboard(group_key))


# ============================================================================
# Examen
# ============================================================================


@dataclass
class ExamSession:
    pool: list[dict[str, Any]]
    index: int = 0
    score: int = 0
    mode: str = "base"  # "base" : on donne le verbe anglais ; "fr" : on donne la traduction
    seen_fr: set[str] = field(default_factory=set)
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


def expected_text(verb: dict[str, Any], mode: str) -> str:
    if mode == "base":
        return f"{fmt_past(verb)} — {fmt_pp(verb)} — {verb['fr']}"
    return f"{verb['base']} — {fmt_past(verb)} — {fmt_pp(verb)}"


def grade(session: ExamSession, parts: list[str]) -> tuple[bool, str]:
    """Retourne (réponse correcte ?, texte de la réponse attendue)."""
    verb = session.current
    if session.mode == "base":
        ok = (
            len(parts) == 3
            and matches(parts[0], verb["past_all"])
            and matches(parts[1], verb["pp_all"])
            and matches(parts[2], [verb["fr"], *verb.get("alt_fr", [])])
        )
        return ok, expected_text(verb, "base")

    # Mode traduction : plusieurs verbes peuvent partager la même traduction (voler, faire, dire...).
    asked = normalize(first_fr(verb))
    candidates = [verb] + [v for v in VERBS if v is not verb and normalize(first_fr(v)) == asked]
    ok = len(parts) == 3 and any(
        normalize(parts[0]) == normalize(v["base"])
        and matches(parts[1], v["past_all"])
        and matches(parts[2], v["pp_all"])
        for v in candidates
    )
    return ok, "  ou  ".join(expected_text(v, "fr") for v in candidates)


async def ask_question(message: Message, session: ExamSession) -> None:
    verb = session.current
    fr_key = normalize(first_fr(verb))
    if fr_key in session.seen_fr:
        session.mode = "base"
    else:
        session.mode = random.choice(["base", "fr"])
        session.seen_fr.add(fr_key)

    number = session.index + 1
    if session.mode == "base":
        prompt = (
            f"📝 <b>Question {number}/{session.total}</b>\n\n"
            f"Verbe : <b>{esc(verb['base'].upper())}</b>\n\n"
            "Donne : <b>Past — Past participle — Traduction</b>\n"
            "Exemple : <code>went - gone - aller</code>"
        )
    else:
        prompt = (
            f"📝 <b>Question {number}/{session.total}</b>\n\n"
            f"Traduction : <b>{esc(first_fr(verb).upper())}</b>\n\n"
            "Donne : <b>Base — Past — Past participle</b>\n"
            "Exemple : <code>go - went - gone</code>"
        )
    await send(message, prompt, reply_markup=question_keyboard(session.index))


async def finish_exam(message: Message, tg_user: Any, context: ContextTypes.DEFAULT_TYPE) -> None:
    session: ExamSession = context.user_data.pop("exam")
    total = session.total
    if session.practice:
        left = len(storage.user(tg_user.id)["weak"])
        await send(
            message,
            "🎯 <b>ENTRAÎNEMENT TERMINÉ !</b>\n\n"
            f"✅ Réponses : <b>{session.score}/{total}</b>\n"
            f"🧩 Verbes difficiles restants : <b>{left}</b>\n\n"
            "<i>Cet entraînement ne compte ni dans les points ni dans le classement.</i>",
            reply_markup=InlineKeyboardMarkup(
                [
                    [InlineKeyboardButton("🎯 Continuer", callback_data="hard")],
                    [InlineKeyboardButton("🏠 Menu principal", callback_data="home")],
                ]
            ),
        )
        return
    mark = int(session.score * 20 / total + 0.5) if total else 0

    user = storage.user(tg_user.id)
    user["total_exams"] += 1
    user["last_score"] = mark
    user["total_questions"] += total
    user["correct_answers"] += session.score
    user["points"] += session.score * POINTS_PER_ANSWER
    add_weekly_points(user, session.score * POINTS_PER_ANSWER)
    new_record = mark > int(user["best"])
    if new_record:
        user["best"] = mark
    await storage.save()

    record_line = "🏆 <b>NOUVEAU RECORD !</b>" if new_record else f"🏆 Ton record : <b>{user['best']}/20</b>"
    await send(
        message,
        "🏁 <b>EXAMEN TERMINÉ !</b>\n\n"
        f"📊 Note : <b>{mark}/20</b>\n"
        f"✅ Réponses : <b>{session.score}/{total}</b>\n"
        f"⭐ Points : <b>{session.score * POINTS_PER_ANSWER}</b>\n"
        f"{record_line}\n\n"
        "Continue à t'entraîner !",
        reply_markup=end_exam_keyboard(),
    )


async def advance_exam(message: Message, tg_user: Any, context: ContextTypes.DEFAULT_TYPE) -> None:
    session: ExamSession = context.user_data["exam"]
    if session.finished:
        await finish_exam(message, tg_user, context)
    else:
        await ask_question(message, session)


async def start_exam(
    query: Any, user_id: int, group_key: str, context: ContextTypes.DEFAULT_TYPE
) -> None:
    user = storage.user(user_id)
    practice = group_key == HARD_GROUP
    if practice:
        pool = hard_verbs(user, QUIZ_SIZE)
        if not pool:
            await safe_edit(query, "🎯 Tu n'as aucun verbe difficile pour le moment. Bravo !", reply_markup=back_keyboard())
            return
    else:
        seen = set(user["seen_exam"].get(group_key, []))
        pool, seen = draw_cycle(verbs_for(group_key), seen, QUIZ_SIZE)
        user["seen_exam"][group_key] = sorted(seen)
        await storage.save()

    session = ExamSession(pool=pool, practice=practice)
    context.user_data["exam"] = session
    await safe_edit(
        query,
        "🚀 Entraînement lancé ! Réponds directement dans le chat."
        if practice
        else "🚀 Examen lancé ! Réponds directement dans le chat.",
    )
    await ask_question(query.message, session)


# ============================================================================
# Commandes
# ============================================================================


async def show_home(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data.pop("exam", None)
    await send(update.effective_message, WELCOME_TEXT, reply_markup=main_keyboard())


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await touch_user(update.effective_user)
    await show_home(update, context)


async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send(update.effective_message, HELP_TEXT)


async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = await touch_user(update.effective_user)
    await send(update.effective_message, render_stats(user))


async def cmd_leaderboard(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_leaderboard(update.effective_message)


async def cmd_name(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    new_name = " ".join(_CONTROL_CHARS.sub("", " ".join(context.args)).split())
    if not new_name:
        await send(message, "Utilisation : <code>/name TonPseudo</code>")
        return
    if len(new_name) > MAX_NAME_LENGTH:
        await send(message, f"Ton pseudo doit contenir {MAX_NAME_LENGTH} caractères maximum.")
        return
    user = await touch_user(update.effective_user)
    user["display_name"] = new_name
    await storage.save()
    await send(message, f"✅ Ton nom public est maintenant : <b>{esc(new_name)}</b>")


async def cmd_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if context.user_data.pop("exam", None) is None:
        await send(update.effective_message, "Aucun examen en cours.")
        return
    await send(update.effective_message, "✅ Examen annulé. Tes statistiques sont conservées.")


async def cmd_voix(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    if not context.args:
        await send(message, "Écris par exemple : <code>/voix go went gone</code>")
        return
    text = ", ".join(context.args) if len(context.args) <= 4 else " ".join(context.args)
    if len(text) > VOICE_COMMAND_MAX:
        await send(message, f"Texte trop long ({VOICE_COMMAND_MAX} caractères maximum).")
        return
    await send(message, f"🎧 {esc(text)}")
    await send_voice(message, context, text)


# ============================================================================
# Réponses texte (examen) et boutons
# ============================================================================


async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    text = (message.text or "").strip()
    if not text:
        return
    await touch_user(update.effective_user)

    session: ExamSession | None = context.user_data.get("exam")
    if session is None:
        if text in GROUP_NAMES:
            await send_revision(message, update.effective_user.id, text, context)
        else:
            await send(message, "Tape /start pour ouvrir le menu.")
        return

    parts = split_answer(text)
    if len(parts) != 3:
        await send(
            message,
            "⚠️ Il faut donner exactement 3 éléments séparés par des tirets.\n"
            "Exemple : <code>went - gone - aller</code>",
        )
        return

    correct, expected = grade(session, parts)
    await record_result(update.effective_user.id, session.current, correct)
    if correct:
        session.score += 1
        await send(message, "✅ Excellent !")
    else:
        await send(message, f"❌ Pas tout à fait.\n✅ Réponse attendue : <b>{esc(expected)}</b>")

    session.index += 1
    await advance_exam(message, update.effective_user, context)


def _int_arg(args: list[str], position: int) -> int | None:
    try:
        return int(args[position])
    except (IndexError, ValueError):
        return None


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    message = query.message
    if not isinstance(message, Message):  # message trop ancien : Telegram ne le rend plus accessible
        return

    tg_user = query.from_user
    await touch_user(tg_user)
    action, *args = (query.data or "").split(":")
    session: ExamSession | None = context.user_data.get("exam")

    if action == "home":
        context.user_data.pop("exam", None)
        await safe_edit(query, WELCOME_TEXT, reply_markup=main_keyboard())

    elif action == "help":
        await safe_edit(query, HELP_TEXT, reply_markup=back_keyboard())

    elif action == "stats":
        await safe_edit(query, render_stats(storage.user(tg_user.id)), reply_markup=back_keyboard())

    elif action == "leaderboard":
        mode = args[0] if args else None
        if mode in ("week", "all"):
            await send_leaderboard(message, weekly=mode == "week", query=query)
        else:
            await send_leaderboard(message)

    elif action == "revision":
        await safe_edit(
            query,
            "📚 <b>CHOISIS UN GROUPE DE RÉVISION</b>\n\nChaque fiche présente 10 verbes à apprendre.",
            reply_markup=group_keyboard("rev"),
        )

    elif action == "hard":
        weak = storage.user(tg_user.id)["weak"]
        if not weak:
            await safe_edit(
                query,
                "🎯 <b>VERBES DIFFICILES</b>\n\nTu n'as aucun verbe difficile pour l'instant.\n"
                "Les verbes que tu rates ou que tu passes en examen apparaîtront ici.",
                reply_markup=back_keyboard(),
            )
        else:
            await safe_edit(
                query,
                f"🎯 <b>VERBES DIFFICILES</b>\n\nTu as <b>{len(weak)}</b> verbe(s) à retravailler.\n"
                "Un verbe quitte la liste après 2 bonnes réponses.",
                reply_markup=hard_keyboard(),
            )

    elif action == "examen":
        await safe_edit(
            query,
            "📝 <b>CHOISIS TON EXAMEN</b>\n\nLes questions sont mélangées et ta note est calculée sur 20.",
            reply_markup=group_keyboard("exam"),
        )

    elif action == "rev":
        group_key = normalize_group_key(args[0]) if args else None
        if group_key:
            await send_revision(message, tg_user.id, group_key, context)

    elif action == "exam":
        group_key = normalize_group_key(args[0]) if args else None
        if group_key:
            await start_exam(query, tg_user.id, group_key, context)

    elif action == "say":
        slow = bool(args[1:2]) and args[1] == "1"
        if args[:1] == ["rev"]:
            text = context.user_data.get("last_batch")
            if text:
                await send_voice(message, context, text, slow)
            else:
                await send(message, "Ouvre d'abord une fiche de révision.")
        elif args[:1] == ["exam"]:
            if session is None or _int_arg(args, 2) != session.index:
                return  # bouton d'une question déjà terminée
            # On ne lit que le mot affiché, jamais la réponse.
            verb = session.current
            if session.mode == "base":
                await send_voice(message, context, verb["base"], slow)
            else:
                await send_voice(message, context, first_fr(verb), slow, voice=TTS_VOICE_FR)

    elif action == "skip":
        if session is None or _int_arg(args, 0) != session.index:
            return  # bouton d'une question déjà terminée
        _, expected = grade(session, [])
        await record_result(tg_user.id, session.current, False)
        await send(message, f"⏭️ Question passée. 0 point.\n✅ Réponse : <b>{esc(expected)}</b>")
        session.index += 1
        await advance_exam(message, tg_user, context)


async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Erreur non gérée", exc_info=context.error)
    if isinstance(update, Update) and update.effective_message:
        with contextlib.suppress(TelegramError):
            await update.effective_message.reply_text("⚠️ Une erreur est survenue. Réessaie, ou tape /start.")


# ============================================================================
# Serveur de santé (Render / UptimeRobot) et démarrage
# ============================================================================


class HealthHandler(BaseHTTPRequestHandler):
    def _respond(self, body: bool) -> None:
        payload = b"Bot is running!"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        if body:
            self.wfile.write(payload)

    def do_GET(self) -> None:
        self._respond(body=True)

    def do_HEAD(self) -> None:
        self._respond(body=False)

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002 - signature imposée
        return


def start_health_server() -> ThreadingHTTPServer:
    port = int(os.getenv("PORT", "10000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), HealthHandler)
    threading.Thread(target=server.serve_forever, name="health-server", daemon=True).start()
    logger.info("Serveur de santé sur le port %d", port)
    return server


async def post_init(app: Application) -> None:
    await app.bot.set_my_commands(
        [
            BotCommand("start", "Menu principal"),
            BotCommand("stats", "Mes statistiques"),
            BotCommand("leaderboard", "Classement"),
            BotCommand("voix", "Écouter un verbe : /voix go went gone"),
            BotCommand("name", "Changer mon pseudo"),
            BotCommand("cancel", "Annuler l'examen"),
            BotCommand("help", "Aide"),
        ]
    )


def main() -> None:
    if not TOKEN:
        raise SystemExit("BOT_TOKEN manquant. Définis la variable d'environnement BOT_TOKEN.")

    app = (
        ApplicationBuilder()
        .token(TOKEN)
        .connect_timeout(10)
        .read_timeout(20)
        .write_timeout(30)  # envoi des fichiers audio
        .pool_timeout(10)
        .post_init(post_init)
        .build()
    )
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("stats", cmd_stats))
    app.add_handler(CommandHandler("leaderboard", cmd_leaderboard))
    app.add_handler(CommandHandler("name", cmd_name))
    app.add_handler(CommandHandler("cancel", cmd_cancel))
    app.add_handler(CommandHandler("voix", cmd_voix))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE, on_text))
    app.add_error_handler(on_error)

    server = start_health_server()
    logger.info("Coach English PRO MAX V6.4 démarré (%d verbes).", len(VERBS))
    try:
        app.run_polling(drop_pending_updates=True, allowed_updates=["message", "callback_query"])
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
