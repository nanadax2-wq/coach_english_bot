"""
Coach English PRO MAX — bot Telegram d'apprentissage des verbes irréguliers anglais.

Révision par groupes, examens notés sur 20, verbes difficiles, statistiques, classements
(général et de la semaine), prononciation (Edge-TTS). Le site web (web.py) tourne dans le même
processus et partage la même base de données (core.py).

Variables d'environnement :
    BOT_TOKEN      (obligatoire)  token fourni par @BotFather
    DATABASE_URL   (conseillé)    PostgreSQL gratuit (Neon) : les données survivent aux redéploiements
    SECRET_KEY     (conseillé)    clé de signature des sessions du site (sinon dérivée de BOT_TOKEN)
    PORT           (Render)       port du site, défaut : 10000
    voir core.py pour les autres (DATABASE_PATH, CREATOR_NAME, PUBLIC_URL, TTS_VOICE...)
"""

from __future__ import annotations

import asyncio
import contextlib
import html
import logging
import os
import time
from datetime import datetime, timezone
from io import BytesIO
from typing import Any

from telegram import (
    BotCommand,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    LinkPreviewOptions,
    Message,
    Update,
)
from telegram.constants import ChatAction, ParseMode
from telegram.error import BadRequest, TelegramError
from telegram.ext import (
    Application,
    ApplicationBuilder,
    ApplicationHandlerStop,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    TypeHandler,
    filters,
)

import core
from core import (
    ADMIN_IDS,
    ALL_GROUPS,
    APP_NAME,
    CONTACTS,
    CONTROL_CHARS,
    CREATOR_NAME,
    GROUP_NAMES,
    HARD_GROUP,
    MAX_NAME_LENGTH,
    POINTS_PER_ANSWER,
    VERBS,
    VERSION,
    ExamSession,
    complete_exam,
    day_line,
    days_until_monday,
    db,
    exam_voice,
    first_fr,
    fmt_past,
    fmt_pp,
    format_link_code,
    last_week_winner,
    leaderboard_rows,
    new_link_code,
    new_reset_code,
    normalize_group_key,
    revision_batch,
    revision_voice_text,
    set_web_password,
    site_url,
    skip_question,
    split_answer,
    start_session,
    submit_answer,
    synthesize,
    temp_password,
    user_stats,
)

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
)
# httpx journalise chaque URL d'appel, qui contient le token du bot : on la coupe.
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)
logging.getLogger("werkzeug").setLevel(logging.WARNING)
logger = logging.getLogger("coach_english")

TOKEN = os.getenv("BOT_TOKEN", "").strip()
VOICE_COOLDOWN = 2.0  # secondes entre deux demandes vocales d'un même utilisateur
VOICE_COMMAND_MAX = 120

def esc(value: object) -> str:
    """Échappe un texte pour le mode HTML de Telegram."""
    return html.escape(str(value), quote=False)

async def touch_user(tg_user: Any) -> dict[str, Any]:
    """Crée / met à jour le profil de l'utilisateur Telegram."""
    user = db().user(tg_user.id)
    changed = False
    username = tg_user.username or ""
    if user["username"] != username:
        user["username"] = username
        changed = True
    if not user["display_name"]:
        user["display_name"] = (tg_user.first_name or "Apprenant")[:MAX_NAME_LENGTH]
        changed = True
    if changed:
        await db().save()
    return user

# ============================================================================
# Voix
# ============================================================================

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

def site_line() -> str:
    url = site_url()
    return f"\n🌐 Site web : {esc(url)}" if url else ""

def contact_line() -> str:
    if not CONTACTS:
        return ""
    links = " | ".join(f'<a href="{esc(url)}">{esc(label)}</a>' for label, url in CONTACTS)
    return f"📬 Contact : {links}\n"

def copyright_line() -> str:
    return f"© {datetime.now(timezone.utc).year} {esc(CREATOR_NAME)}. Tous droits réservés."

def help_text() -> str:
    return (
        "❓ <b>AIDE / HELP</b>\n\n"
        "/start — menu principal\n"
        "/stats — tes statistiques\n"
        "/leaderboard — classement (général et de la semaine)\n"
        "🎯 Menu → Verbes difficiles : les verbes ratés ou passés en examen\n"
        "/lier — relier ton compte au site web (mêmes points partout)\n"
        "/motdepasse — mot de passe du site oublié\n"
        "/name TonPseudo — modifier ton nom public\n"
        "/voix go went gone — écouter une prononciation\n"
        "/cancel — annuler l'examen en cours\n"
        "/about — à propos et créateur\n"
        "/help — cette aide\n\n"
        "<b>Format des réponses en examen</b>\n"
        "Le bot donne une forme (base, past, past participle ou traduction) : envoie les trois autres, "
        "dans l'ordre base - past - participe - traduction.\n"
        "Exemple, si le bot affiche le past <b>WENT</b> : <code>go - gone - aller</code>\n\n"
        "Envoie 1, 2, 3, 4 ou 5 pour ouvrir directement une fiche de révision.\n"
        "Pendant un examen : 🔊 pour écouter, ⏭️ pour passer une question.\n\n"
        f"👨‍💻 Créé par <b>{esc(CREATOR_NAME)}</b>{site_line()}\n"
        f"{contact_line()}"
        f"{copyright_line()}"
    )

def about_text() -> str:
    return (
        f"ℹ️ <b>{esc(APP_NAME)}</b> — version {esc(VERSION)}\n\n"
        f"👨‍💻 Créé par <b>{esc(CREATOR_NAME)}</b>\n\n"
        f"📖 {len(VERBS)} verbes irréguliers du livre, en 5 groupes : révision, examens notés sur 20, "
        "verbes difficiles, classements et prononciation.\n"
        f"🌐 Le même programme existe sur le site web, avec la même base de données : "
        "tu peux aussi t'entraîner sans Telegram."
        f"{site_line()}\n"
        f"{contact_line()}\n"
        f"{copyright_line()}"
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
    rows = [
        [InlineKeyboardButton("📚 Révision / Revision", callback_data="revision")],
        [InlineKeyboardButton("📝 Examen / Exam", callback_data="examen")],
        [InlineKeyboardButton("🎯 Verbes difficiles / Hard verbs", callback_data="hard")],
        [InlineKeyboardButton("📊 Mes statistiques / My stats", callback_data="stats")],
        [InlineKeyboardButton("🏆 Classement / Leaderboard", callback_data="leaderboard")],
    ]
    url = site_url()
    if url:
        rows.append([InlineKeyboardButton("🌐 Ouvrir le site web", url=url)])
        rows.append([InlineKeyboardButton("🔗 Lier mon compte au site", callback_data="link")])
    rows.append([InlineKeyboardButton("❓ Aide / Help", callback_data="help")])
    return InlineKeyboardMarkup(rows)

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

def leaderboard_keyboard(weekly: bool) -> InlineKeyboardMarkup:
    switch = (
        InlineKeyboardButton("🏆 Classement général", callback_data="leaderboard:all")
        if weekly
        else InlineKeyboardButton("📅 Classement de la semaine", callback_data="leaderboard:week")
    )
    return InlineKeyboardMarkup([[switch], [InlineKeyboardButton("🏠 Menu principal", callback_data="home")]])

async def send(message: Message, text: str, **kwargs: Any) -> Message:
    kwargs.setdefault("parse_mode", ParseMode.HTML)
    kwargs.setdefault("link_preview_options", LinkPreviewOptions(is_disabled=True))
    return await message.reply_text(text, **kwargs)

async def safe_edit(query: Any, text: str, **kwargs: Any) -> None:
    kwargs.setdefault("parse_mode", ParseMode.HTML)
    kwargs.setdefault("link_preview_options", LinkPreviewOptions(is_disabled=True))
    try:
        await query.edit_message_text(text, **kwargs)
    except BadRequest as exc:
        if "message is not modified" not in str(exc).lower():
            raise

def render_stats(user: dict[str, Any]) -> str:
    s = user_stats(user)
    return (
        "📊 <b>TES STATISTIQUES</b>\n\n"
        f"🏆 Meilleure note : <b>{s['best']}/20</b>\n"
        f"📌 Dernière note : <b>{s['last_score']}/20</b>\n"
        f"📝 Examens : <b>{s['exams']}</b>\n"
        f"✅ Bonnes réponses : <b>{s['correct']}/{s['total']}</b>\n"
        f"🎯 Précision : <b>{s['accuracy']}%</b>\n"
        f"⭐ Points : <b>{s['points']}</b>\n"
        f"📅 Points cette semaine : <b>{s['week_points']}</b>\n"
        f"🧩 Verbes difficiles : <b>{s['weak']}</b>"
    )

async def send_leaderboard(message: Message, weekly: bool = False, query: Any = None) -> None:
    """Classement général (jamais remis à zéro) ou de la semaine. `query` : modifie le message au lieu d'en envoyer un."""
    rows = leaderboard_rows(weekly)
    lines: list[str] = []
    if weekly:
        winner = last_week_winner()
        if winner:
            lines += [f"🏅 Vainqueur de la semaine dernière : <b>{esc(winner[0])}</b> — {winner[1]} pts", ""]

    if not rows:
        lines.append(
            "📅 Personne n'a encore marqué de points cette semaine. Termine un examen pour ouvrir le classement !"
            if weekly
            else "🏆 Le classement est encore vide. Termine un examen pour gagner des points !"
        )
    else:
        medals = ["🥇", "🥈", "🥉"]
        lines.append("📅 <b>CLASSEMENT DE LA SEMAINE</b>\n" if weekly else "🏆 <b>TOP DES APPRENANTS</b>\n")
        for idx, row in enumerate(rows):
            rank = medals[idx] if idx < len(medals) else f"{idx + 1}."
            if weekly:
                lines.append(f"{rank} <b>{esc(row.name)}</b> — {row.points} pts cette semaine")
                lines.append(f"      <i>{day_line(row.days)}</i>")
            else:
                lines.append(f"{rank} <b>{esc(row.name)}</b> — {row.points} pts | record {row.best}/20")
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
    batch = await revision_batch(user_id, group_key)
    if batch is None:
        await send(message, "🎯 Tu n'as aucun verbe difficile pour le moment. Bravo !", reply_markup=back_keyboard())
        return
    if group_key == HARD_GROUP:
        title = "🎯 Mes verbes difficiles"
    else:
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

    context.user_data["last_batch"] = revision_voice_text(batch)
    await send(message, "\n".join(lines), reply_markup=revision_keyboard(group_key))

# ============================================================================
# Examen
# ============================================================================

QUESTION_FORMS = {
    "base": ("Verbe", "Base"),
    "past": ("Prétérit (past)", "Past"),
    "pp": ("Participe passé", "Past participle"),
    "fr": ("Traduction", "Traduction"),
}

async def ask_question(message: Message, session: ExamSession) -> None:
    mode = session.pick_mode()
    wanted = " — ".join(QUESTION_FORMS[f][1] for f in core.FORMS if f != mode)
    prompt = (
        f"📝 <b>Question {session.index + 1}/{session.total}</b>\n\n"
        f"{QUESTION_FORMS[mode][0]} : <b>{esc(core.shown_word(session.current, mode).upper())}</b>\n\n"
        f"Donne : <b>{wanted}</b>\n"
        "Sépare les trois réponses par des tirets."
    )
    await send(message, prompt, reply_markup=question_keyboard(session.index))

async def finish_exam(message: Message, tg_user: Any, context: ContextTypes.DEFAULT_TYPE) -> None:
    session: ExamSession = context.user_data.pop("exam")
    outcome = await complete_exam(tg_user.id, session)
    if outcome.practice:
        await send(
            message,
            "🎯 <b>ENTRAÎNEMENT TERMINÉ !</b>\n\n"
            f"✅ Réponses : <b>{outcome.score}/{outcome.total}</b>\n"
            f"🧩 Verbes difficiles restants : <b>{outcome.weak_left}</b>\n\n"
            "<i>Cet entraînement ne compte ni dans les points ni dans le classement.</i>",
            reply_markup=InlineKeyboardMarkup(
                [
                    [InlineKeyboardButton("🎯 Continuer", callback_data="hard")],
                    [InlineKeyboardButton("🏠 Menu principal", callback_data="home")],
                ]
            ),
        )
        return

    record_line = "🏆 <b>NOUVEAU RECORD !</b>" if outcome.new_record else f"🏆 Ton record : <b>{outcome.best}/20</b>"
    await send(
        message,
        "🏁 <b>EXAMEN TERMINÉ !</b>\n\n"
        f"📊 Note : <b>{outcome.mark}/20</b>\n"
        f"✅ Réponses : <b>{outcome.score}/{outcome.total}</b>\n"
        f"⭐ Points : <b>{outcome.points}</b>\n"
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
    session = await start_session(user_id, group_key)
    if session is None:
        await safe_edit(query, "🎯 Tu n'as aucun verbe difficile pour le moment. Bravo !", reply_markup=back_keyboard())
        return
    context.user_data["exam"] = session
    if session.practice:
        await safe_edit(query, "🚀 Entraînement lancé ! Réponds directement dans le chat.")
    else:
        await safe_edit(query, "🚀 Examen lancé ! Réponds directement dans le chat.")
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
    await send(update.effective_message, help_text())

async def cmd_about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send(update.effective_message, about_text())

def link_text(tg_id: int) -> str:
    code = new_link_code(tg_id)
    if code is None:
        return "✅ Ton profil est déjà lié à un compte du site web : tes points sont les mêmes partout."
    url = site_url()
    where = f"{esc(url)}/lier" if url else "la page « Lier » du site"
    return (
        "🔗 <b>LIER MON COMPTE AU SITE</b>\n\n"
        f"Ton code : <code>{format_link_code(code)}</code> (valable 10 minutes)\n\n"
        f"1. Ouvre {where}\n"
        "2. Connecte-toi (ou crée un compte gratuit)\n"
        "3. Saisis ce code\n\n"
        "Tes points, tes records et tes verbes difficiles seront fusionnés : plus de doublon, "
        "et tu retrouves tout sur Telegram et sur le site."
    )

async def cmd_lier(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await touch_user(update.effective_user)
    await send(update.effective_message, link_text(update.effective_user.id))

def reset_text(tg_id: int) -> str:
    result = new_reset_code(tg_id)
    if result is None:
        return (
            "🔑 Ce profil Telegram n'est lié à aucun compte du site.\n"
            "Lie-le d'abord avec /lier. Sinon, demande un mot de passe temporaire à l'administrateur."
        )
    code, login = result
    url = site_url()
    where = f"{esc(url)}/mot-de-passe" if url else "la page « Mot de passe oublié » du site"
    return (
        "🔑 <b>MOT DE PASSE OUBLIÉ</b>\n\n"
        f"Ton code : <code>{format_link_code(code)}</code> (valable 10 minutes)\n"
        f"Ton pseudo du site : <code>{esc(login)}</code>\n\n"
        f"1. Ouvre {where}\n"
        "2. Saisis ton pseudo, ce code et ton nouveau mot de passe\n\n"
        "Ne partage ce code avec personne."
    )

async def cmd_motdepasse(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await touch_user(update.effective_user)
    await send(update.effective_message, reset_text(update.effective_user.id))

async def cmd_monid(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send(update.effective_message, f"Ton identifiant Telegram : <code>{update.effective_user.id}</code>")

async def cmd_reset(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Administrateur : donne un mot de passe temporaire à un compte du site."""
    message = update.effective_message
    if str(update.effective_user.id) not in ADMIN_IDS:
        await send(message, "Commande réservée à l'administrateur.")
        return
    import web  # chargé ici : le site partage la boucle asyncio du bot

    pseudo = " ".join(context.args)
    if not pseudo:
        await send(message, "Utilisation : <code>/reset pseudo</code>")
        return
    key = db().find_login(web.normalize_login(pseudo))
    if key is None:
        await send(message, "Aucun compte du site avec ce pseudo.")
        return
    password = temp_password()
    await set_web_password(key, await web.hash_password(password))
    logger.info("Mot de passe temporaire donné par l'administrateur %s au compte %s", update.effective_user.id, key)
    await send(
        message,
        f"✅ Mot de passe temporaire pour <b>{esc(pseudo)}</b> : <code>{esc(password)}</code>\n"
        "Transmets-le en privé. La personne doit le changer dès sa connexion (page « Mon compte »).",
    )

PLAYERS_PER_PAGE = 20

async def cmd_joueurs(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Administrateur : résumé des inscrits (Telegram et site) et liste classée par points."""
    message = update.effective_message
    if str(update.effective_user.id) not in ADMIN_IDS:
        await send(message, "Commande réservée à l'administrateur.")
        return
    try:
        page = max(1, int(context.args[0])) if context.args else 1
    except ValueError:
        page = 1
    week = core.current_week()
    players = [(key, rec) for key, rec in db().data.items() if isinstance(rec, dict)]

    def source(key: str, rec: dict[str, Any]) -> str:
        if key.startswith("w_"):
            return "site"
        return "Telegram+site" if rec.get("web") else "Telegram"

    kinds = [source(k, r) for k, r in players]
    active = sum(1 for _, r in players if r.get("week_id") == week and int(r.get("week_points", 0) or 0) > 0)
    played = sum(1 for _, r in players if int(r.get("total_exams", 0) or 0) > 0)
    players.sort(key=lambda kr: (-int(kr[1].get("points", 0) or 0), core.display_name_of(kr[1]).lower()))
    pages = max(1, -(-len(players) // PLAYERS_PER_PAGE))
    page = min(page, pages)
    chunk = players[(page - 1) * PLAYERS_PER_PAGE : page * PLAYERS_PER_PAGE]
    lines = [
        "👥 <b>JOUEURS INSCRITS</b>\n",
        f"Total : <b>{len(players)}</b>",
        f"Telegram seulement : {kinds.count('Telegram')} | Site seulement : {kinds.count('site')} | Liés : {kinds.count('Telegram+site')}",
        f"Ont passé un examen : {played} | Actifs cette semaine : {active}\n",
    ]
    start = (page - 1) * PLAYERS_PER_PAGE
    for idx, (key, rec) in enumerate(chunk, start=start + 1):
        lines.append(
            f"{idx}. {'🚫 ' if rec.get('blocked') else ''}<b>{esc(core.display_name_of(rec))}</b> ({source(key, rec)}) : "
            f"{int(rec.get('points', 0) or 0)} pts, {int(rec.get('total_exams', 0) or 0)} examen(s) — <code>{esc(key)}</code>"
        )
    if not chunk:
        lines.append("Aucun joueur pour l'instant.")
    lines.append(f"\nPage {page}/{pages}" + (f" : <code>/joueurs {page + 1}</code> pour la suite" if page < pages else ""))
    await send(message, "\n".join(lines))

# ---- administration : bloquer / débloquer / supprimer -----------------------

async def admin_target(update: Update, context: ContextTypes.DEFAULT_TYPE, command: str) -> str | None:
    """Clé du compte visé (identifiant de /joueurs ou pseudo du site), après contrôle des droits."""
    message = update.effective_message
    if str(update.effective_user.id) not in ADMIN_IDS:
        await send(message, "Commande réservée à l'administrateur.")
        return None
    import web

    wanted = " ".join(context.args)
    if not wanted:
        await send(message, f"Utilisation : <code>/{command} identifiant</code> (voir /joueurs) ou pseudo du site.")
        return None
    key = wanted if wanted in db().data else db().find_login(web.normalize_login(wanted))
    if key is None:
        await send(message, "Compte introuvable. Regarde les identifiants avec /joueurs.")
        return None
    if key in ADMIN_IDS:
        await send(message, "Impossible sur un compte administrateur.")
        return None
    return key

async def change_block(update: Update, context: ContextTypes.DEFAULT_TYPE, blocked: bool) -> None:
    key = await admin_target(update, context, "bloquer" if blocked else "debloquer")
    if key is None:
        return
    db().set_blocked(key, blocked)
    await db().save()
    if blocked and key.isdigit():
        context.application.user_data.get(int(key), {}).pop("exam", None)
    logger.info("Compte %s %s par l'administrateur %s", key, "bloqué" if blocked else "débloqué", update.effective_user.id)
    name = esc(core.display_name_of(db().data[key]))
    await send(update.effective_message, f"{'🚫 Bloqué' if blocked else '✅ Débloqué'} : <b>{name}</b>")

async def cmd_bloquer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await change_block(update, context, True)

async def cmd_debloquer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await change_block(update, context, False)

async def cmd_supprimer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    key = await admin_target(update, context, "supprimer")
    if key is None:
        return
    name = esc(core.display_name_of(db().data[key]))
    await send(
        update.effective_message,
        f"⚠️ Supprimer définitivement <b>{name}</b> (<code>{esc(key)}</code>) ?\n"
        "Points, statistiques et accès au site seront effacés. C'est irréversible.",
        reply_markup=InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("🗑️ Oui, supprimer", callback_data=f"del:{key}")],
                [InlineKeyboardButton("Annuler", callback_data="del:")],
            ]
        ),
    )

async def cmd_remisezero(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Administrateur : remet les points du classement général à zéro, après confirmation."""
    message = update.effective_message
    if str(update.effective_user.id) not in ADMIN_IDS:
        await send(message, "Commande réservée à l'administrateur.")
        return
    await send(
        message,
        "⚠️ Remettre à zéro les <b>points du classement général</b> de tous les joueurs ?\n"
        "Les records, les statistiques d'examen et le classement de la semaine sont conservés. C'est irréversible.",
        reply_markup=InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("♻️ Oui, remettre à zéro", callback_data="zero:oui")],
                [InlineKeyboardButton("Annuler", callback_data="zero")],
            ]
        ),
    )

async def refuse_blocked(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Passe avant tous les autres : un compte bloqué ne peut plus rien faire dans le bot."""
    user = update.effective_user
    if user is None:
        return
    record = db().data.get(str(user.id))
    if not record or not record.get("blocked"):
        return
    with contextlib.suppress(TelegramError):
        if update.callback_query:
            await update.callback_query.answer("🚫 Ton compte est bloqué.", show_alert=True)
        elif update.effective_message and update.effective_chat.type == "private":
            await update.effective_message.reply_text("🚫 Ton compte est bloqué. Contacte l'administrateur.")
    raise ApplicationHandlerStop

async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = await touch_user(update.effective_user)
    await send(update.effective_message, render_stats(user))

async def cmd_leaderboard(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_leaderboard(update.effective_message)

async def cmd_name(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    new_name = " ".join(CONTROL_CHARS.sub("", " ".join(context.args)).split())
    if not new_name:
        await send(message, "Utilisation : <code>/name TonPseudo</code>")
        return
    if len(new_name) > MAX_NAME_LENGTH:
        await send(message, f"Ton pseudo doit contenir {MAX_NAME_LENGTH} caractères maximum.")
        return
    user = await touch_user(update.effective_user)
    user["display_name"] = new_name
    await db().save()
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
            "⚠️ Il faut donner exactement 3 éléments séparés par des tirets, dans l'ordre demandé.",
        )
        return

    correct, expected = await submit_answer(update.effective_user.id, session, parts)
    if correct:
        await send(message, "✅ Excellent !")
    else:
        await send(message, f"❌ Pas tout à fait.\n✅ Réponse attendue : <b>{esc(expected)}</b>")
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

    if action == "zero":
        if str(tg_user.id) not in ADMIN_IDS:
            return
        if args != ["oui"]:
            await safe_edit(query, "Remise à zéro annulée.")
            return
        for key, record in list(db().data.items()):
            if isinstance(record, dict) and record.get("points"):
                db().user(key)["points"] = 0
        await db().save()
        logger.info("Classement général remis à zéro par l'administrateur %s", tg_user.id)
        await safe_edit(query, "♻️ Classement général remis à zéro.")

    elif action == "del":
        if str(tg_user.id) not in ADMIN_IDS:
            return
        key = args[0] if args else ""
        if key not in db().data or key in ADMIN_IDS:
            await safe_edit(query, "Suppression annulée." if not key else "Compte introuvable.")
            return
        await db().delete_user(key)
        if key.isdigit():
            context.application.user_data.get(int(key), {}).pop("exam", None)
        logger.info("Compte %s supprimé par l'administrateur %s", key, tg_user.id)
        await safe_edit(query, "🗑️ Compte supprimé.")

    elif action == "home":
        context.user_data.pop("exam", None)
        await safe_edit(query, WELCOME_TEXT, reply_markup=main_keyboard())

    elif action == "help":
        await safe_edit(query, help_text(), reply_markup=back_keyboard())

    elif action == "link":
        await safe_edit(query, link_text(tg_user.id), reply_markup=back_keyboard())

    elif action == "stats":
        await safe_edit(query, render_stats(db().user(tg_user.id)), reply_markup=back_keyboard())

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
        weak = db().user(tg_user.id)["weak"]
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
            text, voice = exam_voice(session)
            await send_voice(message, context, text, slow, voice=voice)

    elif action == "skip":
        if session is None or _int_arg(args, 0) != session.index:
            return  # bouton d'une question déjà terminée
        expected = await skip_question(tg_user.id, session)
        await send(message, f"⏭️ Question passée. 0 point.\n✅ Réponse : <b>{esc(expected)}</b>")
        await advance_exam(message, tg_user, context)

async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Erreur non gérée", exc_info=context.error)
    if isinstance(update, Update) and update.effective_message:
        with contextlib.suppress(TelegramError):
            await update.effective_message.reply_text("⚠️ Une erreur est survenue. Réessaie, ou tape /start.")

# ============================================================================
# Démarrage : bot Telegram + site web dans le même processus
# ============================================================================

async def post_init(app: Application) -> None:
    await app.bot.set_my_commands(
        [
            BotCommand("start", "Menu principal"),
            BotCommand("stats", "Mes statistiques"),
            BotCommand("leaderboard", "Classement"),
            BotCommand("voix", "Écouter un verbe : /voix go went gone"),
            BotCommand("lier", "Lier mon compte au site"),
            BotCommand("motdepasse", "Mot de passe du site oublié"),
            BotCommand("name", "Changer mon pseudo"),
            BotCommand("cancel", "Annuler l'examen"),
            BotCommand("about", "À propos"),
            BotCommand("help", "Aide"),
        ]
    )
    import web  # le site partage la boucle asyncio du bot : un seul processus, une seule base

    with contextlib.suppress(TelegramError):
        web.set_bot_username((await app.bot.get_me()).username or "")
    app.bot_data["web_server"] = web.start_server(asyncio.get_running_loop())

async def post_shutdown(app: Application) -> None:
    server = app.bot_data.pop("web_server", None)
    if server is not None:
        import web

        web.stop_server(server)
    with contextlib.suppress(Exception):
        db().flush()

def main() -> None:
    if not TOKEN:
        raise SystemExit("BOT_TOKEN manquant. Définis la variable d'environnement BOT_TOKEN.")
    core.init_storage()

    app = (
        ApplicationBuilder()
        .token(TOKEN)
        .connect_timeout(10)
        .read_timeout(20)
        .write_timeout(30)  # envoi des fichiers audio
        .pool_timeout(10)
        .post_init(post_init)
        .post_shutdown(post_shutdown)
        .build()
    )
    app.add_handler(TypeHandler(Update, refuse_blocked), group=-1)
    app.add_handler(CommandHandler("remisezero", cmd_remisezero))
    app.add_handler(CommandHandler("bloquer", cmd_bloquer))
    app.add_handler(CommandHandler("debloquer", cmd_debloquer))
    app.add_handler(CommandHandler("supprimer", cmd_supprimer))
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("about", cmd_about))
    app.add_handler(CommandHandler("lier", cmd_lier))
    app.add_handler(CommandHandler("motdepasse", cmd_motdepasse))
    app.add_handler(CommandHandler("monid", cmd_monid))
    app.add_handler(CommandHandler("reset", cmd_reset))
    app.add_handler(CommandHandler("joueurs", cmd_joueurs))
    app.add_handler(CommandHandler("stats", cmd_stats))
    app.add_handler(CommandHandler("leaderboard", cmd_leaderboard))
    app.add_handler(CommandHandler("name", cmd_name))
    app.add_handler(CommandHandler("cancel", cmd_cancel))
    app.add_handler(CommandHandler("voix", cmd_voix))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE, on_text))
    app.add_error_handler(on_error)

    logger.info("%s V%s démarré (%d verbes).", APP_NAME, VERSION, len(VERBS))
    app.run_polling(drop_pending_updates=True, allowed_updates=["message", "callback_query"])

if __name__ == "__main__":
    main()