"""
COACH ENGLISH PRO MAX V5.7 - RENDER / H24 - 165 VERBES
VOIX NORMALE + VOIX LENTE (gTTS) - FIX AUDIO V5.8
"""

from __future__ import annotations

import asyncio
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import logging
import os
from pathlib import Path
import random
import re
import tempfile
import threading
from typing import Any
import unicodedata

from gtts import gTTS
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
)
logger = logging.getLogger("coach_english")

TOKEN = os.getenv("BOT_TOKEN", "").strip()
DATA_FILE = Path(os.getenv("DATA_FILE", "user_data.json"))
DATA_LOCK = threading.RLock()
QUIZ_SIZE = 10
LEADERBOARD_SIZE = 10

VERBS: list[dict[str, Any]] = [
    {"base": "awake", "past": "awoke", "pp": ["awoken"], "fr": "se réveiller", "group": "3"},
    {"base": "bear", "past": "bore", "pp": ["borne"], "fr": "supporter", "group": "5"},
    {"base": "beat", "past": "beat", "pp": ["beaten"], "fr": "battre", "group": "3"},
    {"base": "become", "past": "became", "pp": ["become"], "fr": "devenir", "group": "5"},
    {"base": "begin", "past": "began", "pp": ["begun"], "fr": "commencer", "group": "4"},
    {"base": "bend", "past": "bent", "pp": ["bent"], "fr": "se courber", "group": "2"},
    {"base": "bet", "past": "bet", "pp": ["bet"], "fr": "parier", "group": "1"},
    {"base": "bid", "past": "bid", "pp": ["bid"], "fr": "offrir (un prix)", "group": "1"},
    {"base": "bind", "past": "bound", "pp": ["bound"], "fr": "lier / attacher", "group": "2"},
    {"base": "bite", "past": "bit", "pp": ["bitten"], "fr": "mordre", "group": "3"},
    {"base": "bleed", "past": "bled", "pp": ["bled"], "fr": "saigner", "group": "2"},
    {"base": "blow", "past": "blew", "pp": ["blown"], "fr": "souffler", "group": "5"},
    {"base": "break", "past": "broke", "pp": ["broken"], "fr": "casser / briser", "group": "3"},
    {"base": "breed", "past": "bred", "pp": ["bred"], "fr": "élever", "group": "2"},
    {"base": "bring", "past": "brought", "pp": ["brought"], "fr": "apporter", "group": "2"},
    {"base": "build", "past": "built", "pp": ["built"], "fr": "construire", "group": "2"},
    {"base": "burn", "past": "burnt", "pp": ["burnt"], "fr": "brûler", "group": "2"},
    {"base": "burst", "past": "burst", "pp": ["burst"], "fr": "éclater / crever", "group": "1"},
    {"base": "buy", "past": "bought", "pp": ["bought"], "fr": "acheter", "group": "2"},
    {"base": "cast", "past": "cast", "pp": ["cast"], "fr": "jeter", "group": "1"},
    {"base": "catch", "past": "caught", "pp": ["caught"], "fr": "attraper", "group": "2"},
    {"base": "choose", "past": "chose", "pp": ["chosen"], "fr": "choisir", "group": "3"},
    {"base": "cling", "past": "clung", "pp": ["clung"], "fr": "s'accrocher / se cramponner", "group": "2"},
    {"base": "come", "past": "came", "pp": ["come"], "fr": "venir", "group": "5"},
    {"base": "cost", "past": "cost", "pp": ["cost"], "fr": "coûter", "group": "1"},
    {"base": "creep", "past": "crept", "pp": ["crept"], "fr": "ramper", "group": "2"},
    {"base": "cut", "past": "cut", "pp": ["cut"], "fr": "couper", "group": "1"},
    {"base": "deal", "past": "dealt", "pp": ["dealt"], "fr": "traiter / distribuer", "group": "2"},
    {"base": "dig", "past": "dug", "pp": ["dug"], "fr": "creuser", "group": "2"},
    {"base": "do", "past": "did", "pp": ["done"], "fr": "faire", "group": "5"},
    {"base": "draw", "past": "drew", "pp": ["drawn"], "fr": "dessiner / tirer", "group": "5"},
    {"base": "dream", "past": "dreamt", "pp": ["dreamt"], "fr": "rêver", "group": "2"},
    {"base": "drink", "past": "drank", "pp": ["drunk"], "fr": "boire", "group": "4"},
    {"base": "drive", "past": "drove", "pp": ["driven"], "fr": "conduire", "group": "3"},
    {"base": "dwell", "past": "dwelt", "pp": ["dwelt"], "fr": "habiter / demeurer", "group": "2"},
    {"base": "eat", "past": "ate", "pp": ["eaten"], "fr": "manger", "group": "3"},
    {"base": "fall", "past": "fell", "pp": ["fallen"], "fr": "tomber", "group": "3"},
    {"base": "feed", "past": "fed", "pp": ["fed"], "fr": "nourrir", "group": "2"},
    {"base": "feel", "past": "felt", "pp": ["felt"], "fr": "sentir / éprouver", "group": "2"},
    {"base": "fight", "past": "fought", "pp": ["fought"], "fr": "se battre", "group": "2"},
    {"base": "find", "past": "found", "pp": ["found"], "fr": "trouver", "group": "2"},
    {"base": "flee", "past": "fled", "pp": ["fled"], "fr": "s'enfuir", "group": "2"},
    {"base": "fling", "past": "flung", "pp": ["flung"], "fr": "lancer / jeter", "group": "2"},
    {"base": "fly", "past": "flew", "pp": ["flown"], "fr": "voler", "group": "5"},
    {"base": "forbid", "past": "forbade", "pp": ["forbidden"], "fr": "interdire", "group": "3"},
    {"base": "forget", "past": "forgot", "pp": ["forgotten"], "fr": "oublier", "group": "3"},
    {"base": "forgive", "past": "forgave", "pp": ["forgiven"], "fr": "pardonner", "group": "3"},
    {"base": "freeze", "past": "froze", "pp": ["frozen"], "fr": "geler", "group": "3"},
    {"base": "get", "past": "got", "pp": ["got"], "fr": "avoir", "group": "3"},
    {"base": "give", "past": "gave", "pp": ["given"], "fr": "donner", "group": "3"},
    {"base": "go", "past": "went", "pp": ["gone"], "fr": "aller", "group": "5"},
    {"base": "grind", "past": "ground", "pp": ["ground"], "fr": "moudre / broyer", "group": "2"},
    {"base": "grow", "past": "grew", "pp": ["grown"], "fr": "grandir / pousser", "group": "5"},
    {"base": "hang", "past": "hung", "pp": ["hung"], "fr": "pendre / accrocher", "group": "2"},
    {"base": "have", "past": "had", "pp": ["had"], "fr": "avoir", "group": "2"},
    {"base": "hear", "past": "heard", "pp": ["heard"], "fr": "entendre", "group": "2"},
    {"base": "hide", "past": "hid", "pp": ["hidden"], "fr": "cacher", "group": "3"},
    {"base": "hit", "past": "hit", "pp": ["hit"], "fr": "frapper / atteindre", "group": "1"},
    {"base": "hold", "past": "held", "pp": ["held"], "fr": "tenir", "group": "2"},
    {"base": "hurt", "past": "hurt", "pp": ["hurt"], "fr": "blesser / faire mal", "group": "1"},
    {"base": "keep", "past": "kept", "pp": ["kept"], "fr": "garder", "group": "2"},
    {"base": "kneel", "past": "knelt", "pp": ["knelt"], "fr": "s'agenouiller", "group": "2"},
    {"base": "know", "past": "knew", "pp": ["known"], "fr": "savoir / connaître", "group": "5"},
    {"base": "lay", "past": "laid", "pp": ["laid"], "fr": "poser / étendre", "group": "2"},
    {"base": "lead", "past": "led", "pp": ["led"], "fr": "mener / conduire", "group": "2"},
    {"base": "lean", "past": "leant", "pp": ["leant"], "fr": "s'appuyer", "group": "2"},
    {"base": "leap", "past": "leapt", "pp": ["leapt"], "fr": "sauter / bondir", "group": "2"},
    {"base": "learn", "past": "learnt", "pp": ["learnt"], "fr": "apprendre", "group": "2"},
    {"base": "leave", "past": "left", "pp": ["left"], "fr": "laisser / partir", "group": "2"},
    {"base": "lend", "past": "lent", "pp": ["lent"], "fr": "prêter", "group": "2"},
    {"base": "let", "past": "let", "pp": ["let"], "fr": "laisser / Permettre", "group": "1"},
    {"base": "lie", "past": "lay", "pp": ["lain"], "fr": "être étendu", "group": "5"},
    {"base": "light", "past": "lit", "pp": ["lit"], "fr": "allumer / éclairer", "group": "2"},
    {"base": "lose", "past": "lost", "pp": ["lost"], "fr": "perdre", "group": "2"},
    {"base": "make", "past": "made", "pp": ["made"], "fr": "faire / fabriquer", "group": "2"},
    {"base": "mean", "past": "meant", "pp": ["meant"], "fr": "signifier / vouloir dire", "group": "2"},
    {"base": "meet", "past": "met", "pp": ["met"], "fr": "rencontrer", "group": "2"},
    {"base": "pay", "past": "paid", "pp": ["paid"], "fr": "payer", "group": "2"},
    {"base": "put", "past": "put", "pp": ["put"], "fr": "mettre", "group": "1"},
    {"base": "quit", "past": "quit", "pp": ["quit"], "fr": "quitter", "group": "1"},
    {"base": "read", "past": "read", "pp": ["read"], "fr": "lire", "group": "1"},
    {"base": "rid", "past": "rid", "pp": ["rid"], "fr": "débarrasser", "group": "1"},
    {"base": "ride", "past": "rode", "pp": ["ridden"], "fr": "monter (à cheval, à vélo)", "group": "3"},
    {"base": "ring", "past": "rang", "pp": ["rung"], "fr": "sonner / téléphoner", "group": "4"},
    {"base": "rise", "past": "rose", "pp": ["risen"], "fr": "se lever / monter", "group": "3"},
    {"base": "run", "past": "ran", "pp": ["run"], "fr": "courir", "group": "5"},
    {"base": "saw", "past": "sawed", "pp": ["sawn"], "fr": "scier", "group": "5"},
    {"base": "say", "past": "said", "pp": ["said"], "fr": "dire", "group": "2"},
    {"base": "see", "past": "saw", "pp": ["seen"], "fr": "voir", "group": "3"},
    {"base": "seek", "past": "sought", "pp": ["sought"], "fr": "chercher / rechercher", "group": "2"},
    {"base": "sell", "past": "sold", "pp": ["sold"], "fr": "vendre", "group": "2"},
    {"base": "send", "past": "sent", "pp": ["sent"], "fr": "envoyer", "group": "2"},
    {"base": "set", "past": "set", "pp": ["set"], "fr": "mettre / placer", "group": "1"},
    {"base": "sew", "past": "sewed", "pp": ["sewn"], "fr": "coudre", "group": "5"},
    {"base": "shake", "past": "shook", "pp": ["shaken"], "fr": "secouer / trembler", "group": "3"},
    {"base": "shear", "past": "sheared", "pp": ["shorn"], "fr": "tondre", "group": "5"},
    {"base": "shed", "past": "shed", "pp": ["shed"], "fr": "verser / répandre", "group": "1"},
    {"base": "shine", "past": "shone", "pp": ["shone"], "fr": "briller", "group": "2"},
    {"base": "shoe", "past": "shod", "pp": ["shod"], "fr": "ferrer / chausser", "group": "2"},
    {"base": "shoot", "past": "shot", "pp": ["shot"], "fr": "tirer / fusiller", "group": "2"},
    {"base": "show", "past": "showed", "pp": ["shown"], "fr": "montrer", "group": "5"},
    {"base": "shrink", "past": "shrank", "pp": ["shrunk"], "fr": "rétrécir", "group": "4"},
    {"base": "shut", "past": "shut", "pp": ["shut"], "fr": "fermer", "group": "1"},
    {"base": "sing", "past": "sang", "pp": ["sung"], "fr": "chanter", "group": "4"},
    {"base": "sink", "past": "sank", "pp": ["sunk"], "fr": "couler / sombrer", "group": "4"},
    {"base": "sit", "past": "sat", "pp": ["sat"], "fr": "s'asseoir", "group": "2"},
    {"base": "sleep", "past": "slept", "pp": ["slept"], "fr": "dormir", "group": "2"},
    {"base": "slide", "past": "slid", "pp": ["slid"], "fr": "glisser", "group": "2"},
    {"base": "sling", "past": "slung", "pp": ["slung"], "fr": "lancer / jeter", "group": "2"},
    {"base": "slink", "past": "slunk", "pp": ["slunk"], "fr": "s'éclipser / s'en aller furtivement", "group": "2"},
    {"base": "slit", "past": "slit", "pp": ["slit"], "fr": "fendre", "group": "1"},
    {"base": "smell", "past": "smelt", "pp": ["smelt"], "fr": "sentir", "group": "2"},
    {"base": "sow", "past": "sowed", "pp": ["sown"], "fr": "semer", "group": "5"},
    {"base": "speak", "past": "spoke", "pp": ["spoken"], "fr": "parler", "group": "3"},
    {"base": "speed", "past": "sped", "pp": ["sped"], "fr": "aller vite", "group": "2"},
    {"base": "spell", "past": "spelt", "pp": ["spelt"], "fr": "épeler", "group": "2"},
    {"base": "spend", "past": "spent", "pp": ["spent"], "fr": "dépenser / passer (du temps)", "group": "2"},
    {"base": "spill", "past": "spilt", "pp": ["spilt"], "fr": "renverser", "group": "2"},
    {"base": "spit", "past": "spat", "pp": ["spat"], "fr": "cracher", "group": "2"},
    {"base": "split", "past": "split", "pp": ["split"], "fr": "fendre / diviser", "group": "1"},
    {"base": "spoil", "past": "spoilt", "pp": ["spoilt"], "fr": "gâter / abîmer", "group": "2"},
    {"base": "spread", "past": "spread", "pp": ["spread"], "fr": "répandre / étaler", "group": "1"},
    {"base": "spring", "past": "sprang", "pp": ["sprung"], "fr": "sauter / bondir", "group": "4"},
    {"base": "stand", "past": "stood", "pp": ["stood"], "fr": "être debout", "group": "2"},
    {"base": "steal", "past": "stole", "pp": ["stolen"], "fr": "voler", "group": "3"},
    {"base": "stick", "past": "stuck", "pp": ["stuck"], "fr": "coller", "group": "2"},
    {"base": "sting", "past": "stung", "pp": ["stung"], "fr": "piquer", "group": "2"},
    {"base": "stink", "past": "stank", "pp": ["stunk"], "fr": "puer", "group": "4"},
    {"base": "stride", "past": "strode", "pp": ["stridden"], "fr": "marcher à grands pas", "group": "3"},
    {"base": "strike", "past": "struck", "pp": ["struck"], "fr": "frapper", "group": "2"},
    {"base": "string", "past": "strung", "pp": ["strung"], "fr": "enfiler / attacher", "group": "2"},
    {"base": "strive", "past": "strove", "pp": ["striven"], "fr": "s'efforcer", "group": "3"},
    {"base": "swear", "past": "swore", "pp": ["sworn"], "fr": "jurer", "group": "5"},
    {"base": "sweep", "past": "swept", "pp": ["swept"], "fr": "balayer", "group": "2"},
    {"base": "swell", "past": "swelled", "pp": ["swollen"], "fr": "gonfler / enfler", "group": "5"},
    {"base": "swim", "past": "swam", "pp": ["swum"], "fr": "nager", "group": "4"},
    {"base": "swing", "past": "swung", "pp": ["swung"], "fr": "se balancer / balancer", "group": "2"},
    {"base": "take", "past": "took", "pp": ["taken"], "fr": "prendre", "group": "3"},
    {"base": "teach", "past": "taught", "pp": ["taught"], "fr": "enseigner", "group": "2"},
    {"base": "tear", "past": "tore", "pp": ["torn"], "fr": "déchirer", "group": "5"},
    {"base": "tell", "past": "told", "pp": ["told"], "fr": "dire / raconter", "group": "2"},
    {"base": "think", "past": "thought", "pp": ["thought"], "fr": "penser", "group": "2"},
    {"base": "throw", "past": "threw", "pp": ["thrown"], "fr": "jeter / lancer", "group": "5"},
    {"base": "thrust", "past": "thrust", "pp": ["thrust"], "fr": "enfoncer / pousser", "group": "1"},
    {"base": "tread", "past": "trod", "pp": ["trodden"], "fr": "marcher / piétiner", "group": "3"},
    {"base": "understand", "past": "understood", "pp": ["understood"], "fr": "comprendre", "group": "2"},
    {"base": "wake", "past": "woke", "pp": ["woken"], "fr": "se réveiller", "group": "3"},
    {"base": "wear", "past": "wore", "pp": ["worn"], "fr": "porter", "group": "5"},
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

def _empty_user() -> dict[str, Any]:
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
        "created_at": datetime.now(timezone.utc).isoformat(),
    }

def load_data() -> dict[str, Any]:
    if not DATA_FILE.exists():
        return {}
    try:
        content = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return content if isinstance(content, dict) else {}
    except Exception:
        logger.exception("Erreur lors du chargement de %s", DATA_FILE)
        return {}

DB: dict[str, Any] = load_data()

def save_data() -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_LOCK:
        fd, tmp = tempfile.mkstemp(prefix=".user_", suffix=".tmp", dir=str(DATA_FILE.parent))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(DB, stream, ensure_ascii=False, indent=2)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(tmp, DATA_FILE)
        except Exception:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise

def get_user(uid: int | str) -> dict[str, Any]:
    key = str(uid)
    with DATA_LOCK:
        if key not in DB or not isinstance(DB[key], dict):
            DB[key] = _empty_user()
        for field, default_val in _empty_user().items():
            DB[key].setdefault(field, default_val)
        return DB[key]

def update_profile(tg_user: Any, save: bool = False) -> dict[str, Any]:
    user = get_user(tg_user.id)
    changed = False
    username = tg_user.username or ""
    if username != user.get("username"):
        user["username"] = username
        changed = True
    if not user.get("display_name"):
        user["display_name"] = (tg_user.first_name or "Apprenant")[:24]
        changed = True
    if changed and save:
        save_data()
    return user

def normalize(value: str) -> str:
    cleaned = value.strip().lower().replace("’", "'").replace("‘", "'")
    decomposed = unicodedata.normalize("NFD", cleaned)
    without_accents = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return " ".join(without_accents.split())

def accepted_forms(value: str) -> set[str]:
    return {normalize(part) for part in value.split("/") if normalize(part)}

def accepts(user_input: str, expected: str | list[str]) -> bool:
    candidates = expected if isinstance(expected, list) else [expected]
    allowed: set[str] = set()
    for item in candidates:
        allowed.update(accepted_forms(item))
    return normalize(user_input) in allowed

def accepts_fr(user_input: str, expected_fr: str) -> bool:
    return normalize(user_input) in accepted_forms(expected_fr)

def display_pp(verb: dict[str, Any]) -> str:
    return "/".join(verb["pp"])

def split_answer(raw: str) -> list[str]:
    return [part.strip() for part in re.split(r"[-,;\n]+", raw.strip()) if part.strip()]

def escape_md(text: str) -> str:
    return re.sub(r"([_*\[\]()~`>#+\-=|{}.!])", r"\\\1", text)

def normalize_group_key(key: str) -> str:
    cleaned = key.strip().upper()
    return "ALL" if cleaned == "ALL" else cleaned

def _synthesizer_mp3(text: str, slow: bool, output_path: str) -> None:
    tts = gTTS(text=text, lang="en", slow=slow)
    tts.save(output_path)

# ===== VOIX 🔊 V5.8 FIX - gTTS MP3 -> reply_audio + texte coupé =====
async def envoyer_voice_message(message: Any, texte: str, lent: bool = False) -> None:
    tmp_path: str | None = None
    try:
        if lent:
            mots = [mot for mot in re.split(r"[-,;.\s]+", texte) if mot.strip()]
            texte_a_lire = " ... ".join(mots) if mots else texte
            slow_mode = True
        else:
            texte_a_lire = texte
            slow_mode = False

        # FIX 1 : gTTS bloque sur les longs textes sur Render -> on limite à 400 caractères
        texte_a_lire = texte_a_lire[:400].strip()
        if not texte_a_lire:
            texte_a_lire = texte

        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp_file:
            tmp_path = tmp_file.name

        await asyncio.to_thread(_synthesizer_mp3, texte_a_lire, slow_mode, tmp_path)

        if not tmp_path or not os.path.exists(tmp_path) or os.path.getsize(tmp_path) == 0:
            raise RuntimeError("Le fichier MP3 généré par gTTS est vide ou introuvable.")

        # FIX 2 : gTTS = MP3, donc on utilise reply_audio et PAS reply_voice (qui veut du OGG)
        with open(tmp_path, "rb") as audio_stream:
            await message.reply_audio(
                audio=audio_stream,
                filename="prononciation.mp3",
                title="Prononciation",
            )
    except Exception as e:
        logger.exception("Erreur lors de la génération ou de l'envoi vocal (lent=%s, texte=%r) : %s", lent, texte, e)
        await message.reply_text("⚠️ Impossible d'envoyer la voix pour le moment. Réessaie dans 1 min.")
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                logger.warning("Impossible de supprimer le fichier temporaire %s", tmp_path)

def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("📚 Révision / Revision", callback_data="revision")],
            [InlineKeyboardButton("📝 Examen / Exam", callback_data="examen")],
            [InlineKeyboardButton("📊 Mes statistiques / My stats", callback_data="stats")],
            [InlineKeyboardButton("🏆 Classement / Leaderboard", callback_data="leaderboard")],
            [InlineKeyboardButton("❓ Aide / Help", callback_data="help")],
        ]
    )

def group_keyboard(prefix: str, include_all: bool = False) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(GROUP_NAMES[key], callback_data=f"{prefix}_{key}")]
        for key in GROUP_NAMES
    ]
    if include_all:
        rows.append([InlineKeyboardButton("🎲 Tous les verbes / All verbs", callback_data=f"{prefix}_ALL")])
    rows.append([InlineKeyboardButton("🏠 Menu principal", callback_data="home")])
    return InlineKeyboardMarkup(rows)

def back_keyboard(dest: str = "home") -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Retour", callback_data=dest)]])

def skip_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🔊 Écouter", callback_data="ecouter_exam")],
            [InlineKeyboardButton("🐢 Écouter lentement", callback_data="ecouter_exam_lent")],
            [InlineKeyboardButton("⏭️ Passer / Next", callback_data="skip")],
        ]
    )

def clear_session_data(context: ContextTypes.DEFAULT_TYPE) -> None:
    for key in ("pool", "index", "score", "q", "current", "mode", "total", "seen_fr"):
        context.user_data.pop(key, None)

async def show_home(target: Any, context: ContextTypes.DEFAULT_TYPE, edit: bool = False) -> None:
    clear_session_data(context)
    msg = (
        "👋 *Bienvenue dans Coach English PRO MAX !*\n\n"
        "Ton coach bilingue pour maîtriser les verbes irréguliers.\n\n"
        "📚 *Révision* : apprendre par groupes\n"
        "📝 *Examen* : tester ton niveau et obtenir une note sur 20\n"
        "📊 *Statistiques* : suivre tes progrès\n"
        "🏆 *Classement* : comparer les points des apprenants\n"
        "🔊 *Voix* : écoute la prononciation de chaque verbe\n\n"
        "Choose an option below and let's learn!"
    )
    if edit:
        await target.edit_message_text(msg, parse_mode=ParseMode.MARKDOWN, reply_markup=main_keyboard())
    else:
        await target.reply_text(msg, parse_mode=ParseMode.MARKDOWN, reply_markup=main_keyboard())

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    update_profile(update.effective_user, save=True)
    await show_home(update.effective_message, context)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "❓ *AIDE / HELP*\n\n"
        "/start — Menu principal\n"
        "/stats — Tes statistiques\n"
        "/leaderboard — Classement\n"
        "/name TonPseudo — Modifier ton nom\n"
        "/cancel — Annuler un examen\n"
        "/voix go went gone — Écouter un verbe\n"
        "/help — Aide\n\n"
        "Si le bot affiche GO : `went - gone - aller`\n"
        "Si le bot affiche ALLER : `go - went - gone`\n\n"
        "Tu peux aussi envoyer 1, 2, 3, 4 ou 5 pour réviser.\n"
        "Pendant un examen, clique sur 🔊 pour écouter, ou ⏭️ Passer pour passer une question.",
        parse_mode=ParseMode.MARKDOWN,
    )

async def voix_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.effective_message.reply_text("Écris : /voix go went gone")
        return
    texte = " - ".join(context.args)
    await update.effective_message.reply_text(f"🎧 {texte}")
    await envoyer_voice_message(update.effective_message, texte, lent=False)

async def cancel_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    clear_session_data(context)
    await update.effective_message.reply_text("✅ Exercice annulé. Tes statistiques sont conservées.")

async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update_profile(update.effective_user, save=True)
    total = int(user["total_questions"])
    correct = int(user["correct_answers"])
    acc = round(correct / total * 100) if total else 0
    await update.effective_message.reply_text(
        f"📊 *TES STATISTIQUES*\n\n"
        f"🏆 Meilleure note : *{user['best']}/20*\n"
        f"📝 Examens : *{user['total_exams']}*\n"
        f"✅ Bonnes réponses : *{correct}/{total}*\n"
        f"🎯 Précision : *{acc}%*\n"
        f"⭐ Points : *{user['points']}*\n"
        f"📌 Dernière note : *{user['last_score']}/20*",
        parse_mode=ParseMode.MARKDOWN,
    )

async def leaderboard_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_leaderboard(update.effective_message)

async def name_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    new_name = " ".join(context.args).strip()
    if not new_name:
        await update.effective_message.reply_text("Utilisation : /name TonPseudo")
        return
    if len(new_name) > 24:
        await update.effective_message.reply_text("Ton pseudo doit contenir 24 caractères maximum.")
        return
    user = update_profile(update.effective_user)
    user["display_name"] = new_name
    save_data()
    await update.effective_message.reply_text(f"✅ Ton nom public est maintenant : {escape_md(new_name)}")

async def send_leaderboard(message: Any) -> None:
    ranked: list[tuple[int, int, int, str]] = []
    for _, data in DB.items():
        if not isinstance(data, dict):
            continue
        pts = int(data.get("points", 0) or 0)
        if pts > 0:
            ranked.append(
                (
                    pts,
                    int(data.get("best", 0)),
                    int(data.get("total_exams", 0)),
                    data.get("display_name") or data.get("username") or "Apprenant",
                )
            )
    ranked.sort(key=lambda r: (r[0], r[1], r[2]), reverse=True)
    if not ranked:
        await message.reply_text("🏆 Le classement est encore vide. Termine un examen pour gagner des points !")
        return
    lines = ["🏆 *TOP DES APPRENANTS*\n"]
    medals = ["🥇", "🥈", "🥉"]
    for idx, (pts, best, exams, name) in enumerate(ranked[:LEADERBOARD_SIZE]):
        prefix = medals[idx] if idx < 3 else f"{idx + 1}."
        lines.append(f"{prefix} *{escape_md(name)}* — {pts} pts | record {best}/20 | {exams} examens")
    lines.append("\n⭐ 10 points par bonne réponse.")
    await message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN)

def get_revision_batch(uid: int | str, gk: str, size: int = 10) -> list[dict[str, Any]]:
    group_key = normalize_group_key(gk)
    user = get_user(uid)
    verbs = [v for v in VERBS if group_key == "ALL" or v["group"] == group_key]
    seen = set(user["seen_rev"].get(group_key, []))
    rem = [v for v in verbs if v["base"] not in seen]
    if len(rem) < min(3, len(verbs)):
        seen.clear()
        rem = verbs.copy()
    random.shuffle(rem)
    batch = rem[:size]
    user["seen_rev"][group_key] = list(seen.union(v["base"] for v in batch))
    save_data()
    return batch

async def send_revision(
    message: Any,
    uid: int | str,
    gk: str,
    context: ContextTypes.DEFAULT_TYPE | None = None,
) -> None:
    group_key = normalize_group_key(gk)
    batch = get_revision_batch(uid, group_key)
    title = "Tous les verbes" if group_key == "ALL" else GROUP_NAMES[group_key]
    lines = [f"📚 *{escape_md(title)}*", "", "Base — Past — Past participle — Français", ""]
    for verb in batch:
        lines.append(
            f"• *{escape_md(verb['base'])}* — {escape_md(verb['past'])} — "
            f"{escape_md(display_pp(verb))} — {escape_md(verb['fr'])}"
        )
    lines.extend(["", "👉 Appuie encore sur le même groupe pour découvrir d'autres verbes."])

    if context is not None:
        context.user_data["dernier_batch"] = " . ".join(
            f"{verb['base']} {verb['past']} {verb['pp'][0]}" for verb in batch
        )

    keyboard = InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🔊 Écouter ces verbes", callback_data="ecouter_revision")],
            [InlineKeyboardButton("🐢 Écouter lentement", callback_data="ecouter_revision_lent")],
            [InlineKeyboardButton("🔙 Retour", callback_data="revision")],
        ]
    )
    await message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN, reply_markup=keyboard)

def get_exam_pool(uid: int | str, gk: str) -> list[dict[str, Any]]:
    group_key = normalize_group_key(gk)
    user = get_user(uid)
    verbs = [v for v in VERBS if group_key == "ALL" or v["group"] == group_key]
    seen = set(user["seen_exam"].get(group_key, []))
    rem = [v for v in verbs if v["base"] not in seen]
    if len(rem) < min(5, len(verbs)):
        seen.clear()
        rem = verbs.copy()
    random.shuffle(rem)
    pool = rem[: min(QUIZ_SIZE, len(rem))]
    user["seen_exam"][group_key] = list(seen.union(v["base"] for v in pool))
    save_data()
    return pool

def answer_is_correct(parts: list[str], verb: dict[str, Any], mode: str) -> bool:
    if len(parts) != 3:
        return False
    if mode == "base":
        return (
            accepts(parts[0], verb["past"])
            and accepts(parts[1], verb["pp"])
            and accepts_fr(parts[2], verb["fr"])
        )
    return (
        normalize(parts[0]) == normalize(verb["base"])
        and accepts(parts[1], verb["past"])
        and accepts(parts[2], verb["pp"])
    )

def correct_answer_text(verb: dict[str, Any], mode: str) -> str:
    if mode == "base":
        return f"{verb['past']} — {display_pp(verb)} — {verb['fr']}"
    return f"{verb['base']} — {verb['past']} — {display_pp(verb)}"

async def ask_question(message: Any, context: ContextTypes.DEFAULT_TYPE) -> None:
    pool = context.user_data["pool"]
    verb = pool[context.user_data["index"]]
    context.user_data["current"] = verb

    fr_key = normalize(verb["fr"].split("/")[0].strip())
    seen_fr = context.user_data.get("seen_fr", [])
    if fr_key in seen_fr:
        mode = "base"
    else:
        mode = random.choice(["base", "fr"])
        seen_fr.append(fr_key)
        context.user_data["seen_fr"] = seen_fr

    context.user_data["mode"] = mode
    num = context.user_data["q"] + 1
    total = context.user_data["total"]

    if mode == "base":
        prompt = (
            f"📝 *Question {num}/{total}*\n\n"
            f"Verbe : *{escape_md(verb['base'].upper())}*\n\n"
            f"Donne : *Past — Past participle — Traduction*\n"
            f"Exemple : `went - gone - aller`"
        )
    else:
        frd = verb["fr"].split("/")[0].strip()
        prompt = (
            f"📝 *Question {num}/{total}*\n\n"
            f"Traduction : *{escape_md(frd.upper())}*\n\n"
            f"Donne : *Base — Past — Past participle*\n"
            f"Exemple : `go - went - gone`"
        )
    await message.reply_text(prompt, parse_mode=ParseMode.MARKDOWN, reply_markup=skip_keyboard())

async def finish_exam(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    score = int(context.user_data["score"])
    total = int(context.user_data["total"])
    mark = round(score / total * 20) if total else 0
    user = get_user(update.effective_user.id)
    user["total_exams"] += 1
    user["last_score"] = mark
    user["total_questions"] += total
    user["correct_answers"] += score
    user["points"] += score * 10
    is_new_record = mark > int(user["best"])
    if is_new_record:
        user["best"] = mark
    save_data()

    rec_line = "🏆 *NOUVEAU RECORD !*" if is_new_record else f"🏆 Ton record : *{user['best']}/20*"
    reply_markup = InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🔄 Nouvel examen", callback_data="examen")],
            [InlineKeyboardButton("🏆 Classement", callback_data="leaderboard")],
            [InlineKeyboardButton("🏠 Menu principal", callback_data="home")],
        ]
    )
    await update.effective_message.reply_text(
        f"🏁 *EXAMEN TERMINÉ !*\n\n"
        f"📊 Note : *{mark}/20*\n"
        f"✅ Réponses : *{score}/{total}*\n"
        f"⭐ Points : *{score * 10}*\n"
        f"{rec_line}\n\n"
        f"Continue à t'entraîner !",
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=reply_markup,
    )
    clear_session_data(context)

async def check_answer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    raw = update.effective_message.text or ""
    if not raw.strip():
        return
    uid = update.effective_user.id
    update_profile(update.effective_user)

    if "current" not in context.user_data and raw.strip() in {"1", "2", "3", "4", "5"}:
        await send_revision(update.effective_message, uid, raw.strip(), context=context)
        return

    if "current" not in context.user_data:
        await update.effective_message.reply_text("Tape /start pour ouvrir le menu.")
        return

    parts = split_answer(raw)
    if len(parts) != 3:
        await update.effective_message.reply_text(
            "⚠️ Il faut donner exactement 3 éléments séparés par des tirets.\n"
            "Exemple : `went - gone - aller`",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    verb = context.user_data["current"]
    mode = context.user_data["mode"]
    if mode == "fr":
        base_reponse = normalize(parts[0])
        for candidate in VERBS:
            if normalize(candidate["base"]) == base_reponse:
                trad_demandee = normalize(context.user_data["current"]["fr"].split("/")[0].strip())
                trad_candidat = normalize(candidate["fr"].split("/")[0].strip())
                if trad_demandee == trad_candidat:
                    verb = candidate
                    context.user_data["current"] = candidate
                    break

    if answer_is_correct(parts, verb, mode):
        context.user_data["score"] += 1
        await update.effective_message.reply_text("✅ Excellent ! +10 points")
    else:
        await update.effective_message.reply_text(
            f"❌ Pas tout à fait.\n✅ Réponse attendue : *{escape_md(correct_answer_text(verb, mode))}*",
            parse_mode=ParseMode.MARKDOWN,
        )

    context.user_data["q"] += 1
    context.user_data["index"] += 1
    if context.user_data["q"] >= context.user_data["total"]:
        await finish_exam(update, context)
    else:
        await ask_question(update.effective_message, context)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    uid = query.from_user.id
    update_profile(query.from_user)
    data = query.data or ""

    if data == "home":
        await show_home(query, context, edit=True)
    elif data in ("ecouter_revision", "ecouter_revision_lent"):
        texte = context.user_data.get("dernier_batch", "go went gone")
        lent = data == "ecouter_revision_lent"
        await envoyer_voice_message(query.message, texte, lent=lent)
    elif data in ("ecouter_exam", "ecouter_exam_lent"):
        verb = context.user_data.get("current")
        if verb:
            texte = f"{verb['base']} - {verb['past']} - {verb['pp'][0]}"
            lent = data == "ecouter_exam_lent"
            await envoyer_voice_message(query.message, texte, lent=lent)
        else:
            await query.message.reply_text("Aucune question en cours.")
    elif data == "skip":
        if "current" not in context.user_data:
            await query.message.reply_text("Aucun examen en cours. Tape /start pour commencer.")
            return
        verb = context.user_data["current"]
        mode = context.user_data["mode"]
        await query.message.reply_text(
            f"⏭️ Question passée. 0 point.\n✅ Réponse : *{escape_md(correct_answer_text(verb, mode))}*",
            parse_mode=ParseMode.MARKDOWN,
        )
        context.user_data["q"] += 1
        context.user_data["index"] += 1
        if context.user_data["q"] >= context.user_data["total"]:
            await finish_exam(update, context)
        else:
            await ask_question(query.message, context)
    elif data == "help":
        await query.edit_message_text(
            "❓ *AIDE*\n\n"
            "/start : menu\n"
            "/stats : statistiques\n"
            "/leaderboard : classement\n"
            "/name TonPseudo : changer ton pseudo\n"
            "/voix go went gone : écouter un verbe\n"
            "/cancel : arrêter un examen\n\n"
            "Réponds avec trois éléments séparés par des tirets.\n"
            "Pendant un examen, clique sur 🔊 pour écouter, ⏭️ Passer pour passer une question.",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=back_keyboard(),
        )
    elif data == "revision":
        await query.edit_message_text(
            "📚 *CHOISIS UN GROUPE DE RÉVISION*\n\nChaque fiche te présente des verbes à apprendre.",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=group_keyboard("rev", include_all=True),
        )
    elif data.startswith("rev_"):
        await send_revision(query.message, uid, data.split("_", 1)[1], context=context)
    elif data == "examen":
        await query.edit_message_text(
            "📝 *CHOISIS TON EXAMEN*\n\nLes questions sont mélangées et ta note est calculée sur 20.",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=group_keyboard("exam", include_all=True),
        )
    elif data.startswith("exam_"):
        pool = get_exam_pool(uid, data.split("_", 1)[1])
        if not pool:
            await query.edit_message_text("Aucun verbe disponible.", reply_markup=back_keyboard())
            return
        clear_session_data(context)
        context.user_data["pool"] = pool
        context.user_data["index"] = 0
        context.user_data["score"] = 0
        context.user_data["q"] = 0
        context.user_data["total"] = len(pool)
        context.user_data["seen_fr"] = []
        await query.edit_message_text("🚀 Examen lancé ! Réponds directement dans le chat.")
        await ask_question(query.message, context)
    elif data == "stats":
        user = get_user(uid)
        total = int(user["total_questions"])
        correct = int(user["correct_answers"])
        acc = round(correct / total * 100) if total else 0
        await query.edit_message_text(
            f"📊 *TES STATISTIQUES*\n\n"
            f"🏆 Record : *{user['best']}/20*\n"
            f"📝 Examens : *{user['total_exams']}*\n"
            f"✅ Réponses : *{correct}/{total}*\n"
            f"🎯 Précision : *{acc}%*\n"
            f"⭐ Points : *{user['points']}*",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=back_keyboard(),
        )
    elif data == "leaderboard":
        await send_leaderboard(query.message)

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.exception("Erreur non gérée dans le bot", exc_info=context.error)

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

    def log_message(self, format: str, *args: Any) -> None:
        return

def keep_alive() -> None:
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

def main() -> None:
    if not TOKEN:
        raise SystemExit("BOT_TOKEN manquant. Définis la variable d'environnement BOT_TOKEN.")
    app: Application = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("stats", stats_command))
    app.add_handler(CommandHandler("leaderboard", leaderboard_command))
    app.add_handler(CommandHandler("name", name_command))
    app.add_handler(CommandHandler("cancel", cancel_command))
    app.add_handler(CommandHandler("voix", voix_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_answer))
    app.add_error_handler(error_handler)

    logger.info("Coach English PRO MAX V5.8 démarré.")
    keep_alive()
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()