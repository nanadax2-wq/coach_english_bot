"""Site web de Coach English PRO MAX.

Tourne dans le même processus que le bot Telegram et partage sa base de données (core.py).
Règle d'or : tout accès aux données se fait sur la boucle asyncio du bot. Les vues Flask (threads
werkzeug) n'y touchent jamais directement : elles appellent des fonctions « service » via `call()`.
"""

from __future__ import annotations

import asyncio
import base64
import contextlib
import hashlib
import hmac
import json
import os
import re
import secrets
import threading
import time
from collections import deque
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlsplit

from flask import (
    Flask,
    Response,
    abort,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
)
from jinja2 import DictLoader
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.serving import make_server

import core
import offline
from assets import CSS, FAVICON, ICONS, JS, SW
from core import (
    ALL_GROUPS,
    APP_NAME,
    CREATOR_NAME,
    GROUP_NAMES,
    HARD_GROUP,
    MAX_NAME_LENGTH,
    VERB_INDEX,
    VERBS,
    VERSION,
    ExamSession,
    db,
    first_fr,
    fmt_past,
    fmt_pp,
)
from templates import TEMPLATES

logger = core.logger

LOOP: asyncio.AbstractEventLoop | None = None
BOT_USERNAME = ""
MAX_WEB_ACCOUNTS = 20000
MIN_PASSWORD = 8
MAX_PASSWORD = 128
LOGIN_RE = re.compile(r"^[^\W_](?:[\w .\-]{1,22})[^\W_]$", re.UNICODE)
EXAM_TTL = 2 * 3600
MAX_EXAMS = 500

NAV = [
    ("/", "Accueil"),
    ("/revision", "Révision"),
    ("/verbes", "Verbes"),
    ("/examen", "Examen"),
    ("/difficiles", "À revoir"),
    ("/stats", "Stats"),
    ("/classement", "Classement"),
    ("/aide", "Aide"),
    ("/hors-ligne", "Hors ligne"),
]


def current_lang() -> str:
    lang = request.cookies.get("lang")
    if lang in ("fr", "en"):
        return lang
    return request.accept_languages.best_match(["fr", "en"]) or "fr"


def t(fr: str, en: str) -> str:
    return en if current_lang() == "en" else fr


NAV_EN = ["Home", "Practice", "Verbs", "Exam", "Review", "Stats", "Ranking", "Help", "Offline"]


EXAM_INTRO = "10 questions, note sur 20. Une forme est donnée au hasard, à toi de trouver les trois autres."

EN_MESSAGES = {
    'Ce pseudo est déjà pris.': 'This username is already taken.',
    'Pseudo invalide : 3 à 24 caractères (lettres, chiffres, espace, point, tiret ou _).': 'Invalid username: 3 to 24 characters (letters, digits, space, dot, hyphen or _).',
    'Pseudo modifié. Utilise-le à ta prochaine connexion.': 'Username changed. Use it next time you log in.',
    'Ce compte du site est déjà lié à Telegram.': 'This website account is already linked to Telegram.',
    'Code invalide ou expiré. Tape /lier dans le bot pour en obtenir un nouveau.': 'Invalid or expired code. Type /lier in the bot to get a new one.',
    'Ce profil Telegram est déjà lié à un compte du site.': 'This Telegram profile is already linked to a website account.',
    'Forme identique (base = past = participe)': 'Same form (base = past = participle)',
    '1️⃣ Forme identique (base = past = participe)': '1️⃣ Same form (base = past = participle)',
    'Passé = participe passé': 'Past = past participle',
    '2️⃣ Passé = participe passé': '2️⃣ Past = past participle',
    'Participes passés en -EN': 'Past participles in -EN',
    '3️⃣ Participes passés en -EN': '3️⃣ Past participles in -EN',
    'Modèle I – A – U': 'I – A – U pattern',
    '4️⃣ Modèle I – A – U': '4️⃣ I – A – U pattern',
    'Autres verbes irréguliers': 'Other irregular verbs',
    '5️⃣ Autres verbes irréguliers': '5️⃣ Other irregular verbs',
    'Pseudo ou code incorrect, ou code expiré. Tape /motdepasse dans le bot pour en obtenir un nouveau.': 'Wrong username or code, or expired code. Type /motdepasse in the bot to get a new one.', 'Compte introuvable.': 'Account not found.', 'Le mot de passe actuel est incorrect.': 'The current password is wrong.', 'Erreur.': 'Error.', 'Lier mon compte Telegram': 'Link my Telegram account', 'Lier mon compte': 'Link my account', 'Connecte-toi (ou crée un compte) avant de saisir le code reçu dans le bot.': 'Log in (or create an account) before entering the code from the bot.', "Trop d'essais. Réessaie dans quelques minutes.": 'Too many attempts. Try again in a few minutes.', 'Comptes liés. Tes points du site et de Telegram sont maintenant fusionnés.': 'Accounts linked. Your website and Telegram points are now merged.', 'Mot de passe modifié. Tu peux te connecter.': 'Password changed. You can log in.', 'Mot de passe modifié. Les autres appareils connectés à ce compte ont été déconnectés.': 'Password changed. Other devices signed in to this account have been logged out.', 'Mon compte': 'My account', 'Connecte-toi pour modifier ton mot de passe.': 'Log in to change your password.', 'Examen': 'Exam', 'Connecte-toi pour passer un examen noté sur 20 et gagner des points.': 'Log in to take an exam scored out of 20 and earn points.', 'Connecte-toi pour passer un examen.': 'Log in to take an exam.', 'Connecte-toi pour voir ton résultat.': 'Log in to see your result.', 'Examen abandonné. Tes statistiques sont conservées.': 'Exam stopped. Your statistics are kept.', 'Choisis ton examen': 'Choose your exam', '10 questions, note sur 20. Une forme est donnée au hasard, à toi de trouver les trois autres.': '10 questions, scored out of 20. You get one random form and find the other three.', 'Commencer': 'Start', 'Résultat': 'Result', 'Remplis les trois cases.': 'Fill in every box.', 'Révision': 'Practice', 'Choisis un groupe de révision': 'Choose a group to practise', 'Chaque fiche présente 10 verbes à apprendre, avec la prononciation. Aucun compte nécessaire.': 'Each set has 10 verbs to learn, with audio. No account needed.', 'Verbes à revoir': 'Verbs to review', 'Connecte-toi pour réviser tes verbes à revoir.': 'Log in to study your verbs to review.', 'Tous les verbes': 'All verbs', 'Mes statistiques': 'My statistics', 'Connecte-toi pour voir ta progression.': 'Log in to see your progress.', 'Classement': 'Leaderboard', 'À propos': 'About', 'Aide': 'Help', 'Inscription': 'Sign up', 'Connexion': 'Log in', 'Mot de passe oublié': 'Forgot your password', 'Juste.': 'Correct.', 'Pas tout à fait.': 'Not quite.', 'Question passée, 0 point.': 'Question skipped, 0 points.', 'Prétérit': 'Past simple', 'Participe passé': 'Past participle', 'Traduction': 'Translation', 'Base': 'Base form', 'Verbe': 'Verb'}


def tr(message: str) -> str:
    """Traduit un message produit en français (services, erreurs) quand le visiteur est en anglais."""
    return EN_MESSAGES.get(message, message) if current_lang() == "en" else message


def tr_days(text: str) -> str:
    if current_lang() == "en":
        for fr, en in zip(core.DAY_ABBR, ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")):
            text = text.replace(fr, en)
    return text


def set_bot_username(name: str) -> None:
    global BOT_USERNAME
    BOT_USERNAME = name.lstrip("@")


def telegram_link() -> str:
    return f"https://t.me/{BOT_USERNAME}" if BOT_USERNAME else ""


# ============================================================================
# Pont vers la boucle asyncio du bot
# ============================================================================


def call(coro: Awaitable[Any], timeout: float = 30.0) -> Any:
    """Exécute une coroutine sur la boucle du bot et attend son résultat (depuis un thread de vue)."""
    if LOOP is None:
        raise RuntimeError("boucle asyncio non initialisée")
    future = asyncio.run_coroutine_threadsafe(coro, LOOP)  # type: ignore[arg-type]
    try:
        return future.result(timeout=timeout)
    except BaseException:
        future.cancel()
        raise


async def _sync_on_loop(fn: Callable[..., Any], *args: Any) -> Any:
    return fn(*args)


def on_loop(fn: Callable[..., Any], *args: Any) -> Any:
    """Exécute une fonction synchrone qui touche aux données, sur la boucle du bot."""
    return call(_sync_on_loop(fn, *args))


# ============================================================================
# Limitation de débit (mémoire) et mots de passe
# ============================================================================


class RateLimiter:
    def __init__(self, limit: int, window: float, max_keys: int = 5000) -> None:
        self.limit, self.window, self.max_keys = limit, window, max_keys
        self._hits: dict[str, deque[float]] = {}
        self._lock = threading.Lock()

    def _prune(self, q: deque[float], now: float) -> None:
        while q and now - q[0] > self.window:
            q.popleft()

    def blocked(self, key: str) -> bool:
        now = time.monotonic()
        with self._lock:
            q = self._hits.get(key)
            if not q:
                return False
            self._prune(q, now)
            return len(q) >= self.limit

    def hit(self, key: str) -> None:
        now = time.monotonic()
        with self._lock:
            if len(self._hits) >= self.max_keys:
                for k in [k for k, q in self._hits.items() if not q or now - q[-1] > self.window]:
                    del self._hits[k]
                if len(self._hits) >= self.max_keys:
                    self._hits.clear()
            q = self._hits.setdefault(key, deque())
            self._prune(q, now)
            q.append(now)

    def reset(self, key: str) -> None:
        with self._lock:
            self._hits.pop(key, None)


LOGIN_FAIL_IP = RateLimiter(10, 600)
LOGIN_FAIL_NAME = RateLimiter(6, 600)
REGISTER_IP = RateLimiter(5, 3600)
VOICE_IP = RateLimiter(40, 60)
LINK_FAIL = RateLimiter(5, 600)
RESET_FAIL_IP = RateLimiter(8, 600)
RESET_FAIL_NAME = RateLimiter(5, 600)
PASSWORD_FAIL = RateLimiter(5, 600)

_SCRYPT = (2**14, 8, 1)
_DUMMY_SALT = os.urandom(16)


def _scrypt(password: str, salt: bytes) -> bytes:
    n, r, p = _SCRYPT
    return hashlib.scrypt(password.encode("utf-8"), salt=salt, n=n, r=r, p=p, maxmem=64 * 1024 * 1024, dklen=32)


def hash_password_sync(password: str) -> str:
    salt = os.urandom(16)
    n, r, p = _SCRYPT
    return f"scrypt${n}${r}${p}${salt.hex()}${_scrypt(password, salt).hex()}"


def verify_password_sync(password: str, stored: str | None) -> bool:
    """Temps comparable que le compte existe ou non (mot de passe factice)."""
    try:
        if not stored:
            raise ValueError
        algo, n, r, p, salt_hex, hash_hex = stored.split("$")
        if algo != "scrypt" or (int(n), int(r), int(p)) != _SCRYPT:
            raise ValueError
        expected = bytes.fromhex(hash_hex)
        actual = _scrypt(password, bytes.fromhex(salt_hex))
        return hmac.compare_digest(actual, expected)
    except (ValueError, TypeError):
        _scrypt(password, _DUMMY_SALT)
        return False


async def hash_password(password: str) -> str:
    return await asyncio.to_thread(hash_password_sync, password)


async def verify_password(password: str, stored: str | None) -> bool:
    return await asyncio.to_thread(verify_password_sync, password, stored)


# ============================================================================
# Examens en cours (état côté serveur, jamais dans le cookie)
# ============================================================================


@dataclass
class WebExam:
    uid: str
    session: ExamSession
    picked: int = -1  # index de la question dont le sens (base/fr) est déjà tiré
    feedback: dict[str, str] | None = None
    result: core.ExamOutcome | None = None
    touched: float = field(default_factory=time.monotonic)

    def feedback_pop(self) -> dict[str, str] | None:
        fb, self.feedback = self.feedback, None
        return fb


EXAMS: dict[str, WebExam] = {}  # accédé uniquement depuis la boucle du bot


def _purge_exams() -> None:
    now = time.monotonic()
    for key in [k for k, e in EXAMS.items() if now - e.touched > EXAM_TTL]:
        del EXAMS[key]
    while len(EXAMS) > MAX_EXAMS:
        EXAMS.pop(min(EXAMS, key=lambda k: EXAMS[k].touched))


# ============================================================================
# Services (exécutés sur la boucle du bot)
# ============================================================================


def normalize_login(name: str) -> str:
    return " ".join(name.split()).casefold()


def clean_name(raw: str) -> str:
    return " ".join(core.CONTROL_CHARS.sub("", raw).split())


async def svc_register(login: str, name: str, pw_hash: str) -> str | None:
    store = db()
    if store.find_login(login) is not None:
        return None
    if sum(1 for k in store.data if k.startswith("w_")) >= MAX_WEB_ACCOUNTS:
        raise RuntimeError("limite de comptes atteinte")
    key = store.create_web_user(login, name, pw_hash)
    await store.save()
    return key


async def svc_login_lookup(login: str) -> tuple[str, str, str, int] | None:
    store = db()
    key = store.find_login(login)
    if key is None or store.data[key].get("blocked"):
        return None
    record = store.data[key]
    return key, str(record["web"]["pw"]), core.display_name_of(record), int(record["web"].get("v", 0))


async def svc_profile(uid: str) -> dict[str, Any] | None:
    record = db().data.get(uid)
    if not isinstance(record, dict) or record.get("blocked"):
        return None
    web = record.get("web") if isinstance(record.get("web"), dict) else {}
    return {"name": core.display_name_of(record), "weak": len(record.get("weak") or {}), "pv": int(web.get("v", 0))}


def svc_home() -> dict[str, Any]:
    return {"learners": db().learners()}


async def svc_link(uid: str, code: str) -> tuple[str | None, str]:
    """Relie le compte du site à un profil Telegram. Retourne (nouvelle clé, '') ou (None, erreur)."""
    new_key, error = await core.link_accounts(uid, code)
    if new_key is not None:
        for token in [t for t, e in EXAMS.items() if e.uid == uid]:
            del EXAMS[token]
    return new_key, error


async def svc_reset_password(login: str, code: str, new_password: str) -> str | None:
    """Mot de passe oublié (code reçu dans le bot). Retourne None si tout va bien, sinon un message d'erreur."""
    key = core.check_reset_code(login, code)
    if key is None:
        return "Pseudo ou code incorrect, ou code expiré. Tape /motdepasse dans le bot pour en obtenir un nouveau."
    pw_hash = await hash_password(new_password)
    core.consume_reset_code(code)
    await core.set_web_password(key, pw_hash)
    return None


async def svc_change_password(uid: str, current: str, new_password: str) -> tuple[int | None, str]:
    record = db().data.get(uid)
    web = record.get("web") if isinstance(record, dict) else None
    if not isinstance(web, dict):
        return None, "Compte introuvable."
    if not await verify_password(current, str(web.get("pw", ""))):
        return None, "Le mot de passe actuel est incorrect."
    version = await core.set_web_password(uid, await hash_password(new_password))
    return version, ""


async def svc_rename(uid: str, current: str, login: str, name: str) -> str:
    """Retourne '' si le pseudo a changé, sinon un message d'erreur."""
    record = db().data.get(uid)
    web = record.get("web") if isinstance(record, dict) else None
    if not isinstance(web, dict):
        return "Compte introuvable."
    if not await verify_password(current, str(web.get("pw", ""))):
        return "Le mot de passe actuel est incorrect."
    if not db().rename_web_user(uid, login, name):
        return "Ce pseudo est déjà pris."
    await db().save()
    return ""


def svc_stats(uid: str) -> dict[str, Any] | None:
    if uid not in db().data:
        return None
    store = db()
    stats = core.user_stats(store.user(uid))
    stats["days_text"] = core.day_line(stats.pop("week_days"))
    return stats


def svc_board(weekly: bool) -> dict[str, Any]:
    rows = [
        {"name": r.name, "points": r.points, "best": r.best, "days_text": core.day_line(r.days)}
        for r in core.leaderboard_rows(weekly)
    ]
    winner = core.last_week_winner() if weekly else None
    return {"rows": rows, "winner": winner, "days_left": core.days_until_monday()}


async def svc_revision(uid: str | None, group: str) -> list[dict[str, Any]] | None:
    return await core.revision_batch(uid, group)


def svc_weak(uid: str) -> list[dict[str, Any]]:
    weak = db().user(uid)["weak"]
    verbs = [v for v in VERBS if weak.get(v["base"], 0) > 0]
    verbs.sort(key=lambda v: -weak[v["base"]])
    return verbs


async def svc_start_exam(uid: str, group: str) -> str | None:
    session_obj = await core.start_session(uid, group)
    if session_obj is None:
        return None
    _purge_exams()
    token = secrets.token_urlsafe(16)
    EXAMS[token] = WebExam(uid=uid, session=session_obj)
    return token


def _exam_of(uid: str, token: str | None) -> WebExam | None:
    exam = EXAMS.get(token or "")
    if exam is None or exam.uid != uid:
        return None
    exam.touched = time.monotonic()
    return exam


FORM_LABELS = {"base": "Base", "past": "Prétérit", "pp": "Participe passé", "fr": "Traduction"}


def svc_exam_state(uid: str, token: str | None) -> dict[str, Any] | None:
    """Instantané de la question courante (tire la forme donnée une seule fois)."""
    exam = _exam_of(uid, token)
    if exam is None:
        return None
    sess = exam.session
    if sess.finished:
        return {"state": "finished", "result": exam.result, "feedback": exam.feedback_pop()}
    if exam.picked != sess.index:
        sess.pick_mode()
        exam.picked = sess.index
    verb = sess.current
    return {
        "state": "question",
        "index": sess.index,
        "number": sess.index + 1,
        "total": sess.total,
        "percent": round(sess.index * 100 / sess.total) if sess.total else 0,
        "mode": sess.mode,
        "word": core.shown_word(verb, sess.mode),
        "given": FORM_LABELS[sess.mode],
        "labels": [FORM_LABELS[f] for f in core.FORMS if f != sess.mode],
        "practice": sess.practice,
        "feedback": exam.feedback_pop(),
    }


async def svc_answer(uid: str, token: str | None, index: int, parts: list[str]) -> str:
    """Retourne 'stale' (question périmée), 'next' ou 'done'."""
    exam = _exam_of(uid, token)
    if exam is None:
        return "none"
    sess = exam.session
    if sess.finished or index != sess.index or exam.picked != sess.index:
        return "stale"
    correct, expected = await core.submit_answer(uid, sess, parts)
    exam.feedback = (
        {"kind": "good", "text": "Juste."}
        if correct
        else {"kind": "wrong", "text": "Pas tout à fait.", "expected": expected}
    )
    return await _after_step(uid, exam)


async def svc_skip(uid: str, token: str | None, index: int) -> str:
    exam = _exam_of(uid, token)
    if exam is None:
        return "none"
    sess = exam.session
    if sess.finished or index != sess.index or exam.picked != sess.index:
        return "stale"
    expected = await core.skip_question(uid, sess)
    exam.feedback = {"kind": "skip", "text": "Question passée, 0 point.", "expected": expected}
    return await _after_step(uid, exam)


async def _after_step(uid: str, exam: WebExam) -> str:
    if exam.session.finished:
        if exam.result is None:
            exam.result = await core.complete_exam(uid, exam.session)
        return "done"
    return "next"


def svc_abandon(uid: str, token: str | None) -> None:
    exam = _exam_of(uid, token)
    if exam is not None:
        del EXAMS[token]  # type: ignore[arg-type]


def svc_exam_voice(uid: str, token: str | None, index: int) -> tuple[str, str | None] | None:
    exam = _exam_of(uid, token)
    if exam is None or exam.session.finished or exam.picked != exam.session.index or index != exam.session.index:
        return None
    return core.exam_voice(exam.session)  # uniquement le mot affiché, jamais la réponse


# ============================================================================
# Application Flask
# ============================================================================


def _make_secret_key() -> str:
    explicit = os.getenv("SECRET_KEY", "").strip()
    if explicit:
        return explicit
    token = os.getenv("BOT_TOKEN", "").strip()
    if token:
        return hashlib.sha256(("coach-english-web:" + token).encode()).hexdigest()
    logger.warning("SECRET_KEY et BOT_TOKEN absents : clé aléatoire, les sessions seront perdues au redémarrage.")
    return secrets.token_hex(32)


def create_app() -> Flask:
    app = Flask(__name__, static_folder=None)
    app.jinja_env.loader = DictLoader(TEMPLATES)
    app.jinja_env.auto_reload = False
    app.secret_key = _make_secret_key()
    secure = os.getenv("COOKIE_SECURE", "").lower() in ("1", "true", "yes") or bool(os.getenv("RENDER"))
    app.config.update(
        SESSION_COOKIE_NAME="ce_session",
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=secure,
        PERMANENT_SESSION_LIFETIME=30 * 24 * 3600,
        MAX_CONTENT_LENGTH=16 * 1024,
        MAX_FORM_MEMORY_SIZE=16 * 1024,
        JSON_AS_ASCII=False,
    )
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)  # type: ignore[method-assign]

    css_v = hashlib.sha1(CSS.encode()).hexdigest()[:8]
    js_v = hashlib.sha1(JS.encode()).hexdigest()[:8]
    off_v = hashlib.sha1(offline.JS.encode()).hexdigest()[:8]
    offline_files = ["/hors-ligne", f"/static/style.css?v={css_v}", f"/static/offline.js?v={off_v}", "/favicon.svg"]
    sw_v = hashlib.sha1((css_v + off_v + SW + TEMPLATES["offline.html"]).encode()).hexdigest()[:8]
    sw_body = SW.replace("__VERSION__", sw_v).replace("__FILES__", json.dumps(offline_files))

    # ---- sécurité ----------------------------------------------------------
    def csrf_token() -> str:
        token = session.get("csrf")
        if not token:
            token = session["csrf"] = secrets.token_urlsafe(24)
        return token

    @app.before_request
    def protect() -> Response | None:
        if request.method not in ("GET", "HEAD", "OPTIONS"):
            origin = request.headers.get("Origin")
            if origin and origin != "null" and urlsplit(origin).netloc != request.host:
                abort(403)
            sent = request.form.get("csrf", "")
            expected = session.get("csrf", "")
            if not expected or not hmac.compare_digest(sent.encode(), expected.encode()):
                abort(403)
        return None

    @app.after_request
    def headers(resp: Response) -> Response:
        resp.headers["Content-Security-Policy"] = (
            "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
            "media-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; "
            "form-action 'self'; frame-ancestors 'none'"
        )
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["X-Frame-Options"] = "DENY"
        resp.headers["Referrer-Policy"] = "same-origin"
        resp.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        if request.is_secure:
            resp.headers["Strict-Transport-Security"] = "max-age=31536000"
        if "Cache-Control" not in resp.headers:
            resp.headers["Cache-Control"] = "no-store"
        return resp

    # ---- aides -------------------------------------------------------------
    def client_ip() -> str:
        return request.remote_addr or "?"

    def current_uid() -> str | None:
        uid = session.get("uid")
        return uid if isinstance(uid, str) else None

    def require_user() -> tuple[str, dict[str, Any]] | None:
        """(uid, profil) si connecté avec un compte valide, sinon None (la session est nettoyée)."""
        uid = current_uid()
        if uid is None:
            return None
        profile = call(svc_profile(uid))
        if profile is None:
            session.clear()
            return None
        if session.get("pv", 0) != profile["pv"]:  # le mot de passe a changé depuis l'ouverture de cette session
            session.clear()
            return None
        session["name"] = profile["name"]
        return uid, profile

    def login_wall(heading: str, message: str) -> Response:
        return Response(render_template("login_required.html", title=heading, heading=heading, message=message, next=request.full_path.rstrip("?")), 401)

    def safe_next(target: str | None) -> str:
        if not target or not target.startswith("/") or target.startswith("//") or "\\" in target:
            return "/"
        return target

    @app.context_processor
    def inject() -> dict[str, Any]:
        return {
            "app_name": APP_NAME,
            "version": VERSION,
            "creator": CREATOR_NAME,
            "verb_count": len(VERBS),
            "nav": [(h, t(label, NAV_EN[i])) for i, (h, label) in enumerate(NAV)],
            "lang": current_lang(),
            "t": t,
            "tr": tr,
            "tr_days": tr_days,
            "path": request.path,
            "user_name": session.get("name") if current_uid() else None,
            "csrf": csrf_token,
            "fmt_past": fmt_past,
            "fmt_pp": fmt_pp,
            "css_v": css_v,
            "js_v": js_v,
            "year": datetime.now(timezone.utc).year,
            "tg_link": telegram_link(),
            "contacts": core.CONTACTS,
            "can_link": bool(current_uid() and current_uid().startswith("w_")),
        }

    # ---- ressources statiques ---------------------------------------------
    def static_response(body: str, mime: str, version: str) -> Response:
        etag = f'"{version}"'
        if request.headers.get("If-None-Match") == etag:
            resp = Response(status=304)
        else:
            resp = Response(body, mimetype=mime)
        resp.headers["ETag"] = etag
        resp.headers["Cache-Control"] = "public, max-age=86400"
        return resp

    @app.get("/static/style.css")
    def style() -> Response:
        return static_response(CSS, "text/css", css_v)

    @app.get("/static/app.js")
    def script() -> Response:
        return static_response(JS, "text/javascript", js_v)

    @app.get("/static/offline.js")
    def offline_script() -> Response:
        return static_response(offline.JS, "text/javascript", off_v)

    @app.get("/hors-ligne")
    def offline_page() -> str:
        # aucune donnée personnelle ici : la page est gardée telle quelle dans le téléphone
        return render_template("offline.html", css_v=css_v, off_v=off_v, app_name=APP_NAME,
                               creator=CREATOR_NAME, year=datetime.now(timezone.utc).year)

    @app.get("/favicon.svg")
    def favicon() -> Response:
        return static_response(FAVICON, "image/svg+xml", "fav3")

    @app.get("/manifest.webmanifest")
    def manifest() -> Response:
        icons = [
            {"src": f"/icon-{size}.png", "sizes": f"{size}x{size}", "type": "image/png", "purpose": purpose}
            for size in (192, 512)
            for purpose in ("any", "maskable")
        ]
        resp = jsonify(
            id="/", name=APP_NAME, short_name="Coach English", lang="fr", start_url="/", scope="/",
            display="standalone", related_applications=[{"platform": "webapp", "url": request.url_root + "manifest.webmanifest"}], background_color="#fbf8f2", theme_color="#1d4ed8", icons=icons,
        )
        resp.mimetype = "application/manifest+json"
        return resp

    @app.get("/icon-<int:size>.png")
    def icon(size: int) -> Response:
        if size not in ICONS:
            abort(404)
        resp = Response(base64.b64decode(ICONS[size]), mimetype="image/png")
        resp.headers["Cache-Control"] = "public, max-age=86400"
        return resp

    @app.get("/sw.js")
    def service_worker() -> Response:
        return Response(sw_body, mimetype="text/javascript", headers={"Cache-Control": "no-cache"})

    @app.get("/robots.txt")
    def robots() -> Response:
        return Response("User-agent: *\nDisallow: /voix/\nDisallow: /examen\nAllow: /\n", mimetype="text/plain")

    @app.get("/langue/<code>")
    def set_language(code: str) -> Response:
        if code not in ("fr", "en"):
            abort(404)
        resp = redirect(safe_next(request.args.get("next")))
        resp.set_cookie("lang", code, max_age=365 * 24 * 3600, samesite="Lax", secure=secure, httponly=True)
        return resp

    @app.get("/healthz")
    def healthz() -> Response:
        return jsonify(status="ok", version=VERSION)

    # ---- pages publiques ---------------------------------------------------
    @app.get("/")
    def home() -> str:
        votd = VERBS[datetime.now(timezone.utc).date().toordinal() % len(VERBS)]  # même verbe toute la journée
        return render_template("home.html", title=None, votd=votd, **on_loop(svc_home))

    @app.get("/verbes")
    def verbs_page() -> str:
        q = clean_name(request.args.get("q", ""))[:40]
        grp = request.args.get("g", "")
        if grp not in GROUP_NAMES:
            grp = ""
        needle = core.normalize(q)
        found = [
            v
            for v in VERBS
            if (not grp or v["group"] == grp)
            and (
                not needle
                or needle in core.normalize(v["base"])
                or needle in core.normalize(v["fr"])
                or any(needle in core.normalize(x) for x in (v["past_all"] + v["pp_all"] + v.get("alt_fr", [])))
            )
        ]
        return render_template("verbs.html", title="Tous les verbes", verbs=found, q=q, g=grp, groups=list(GROUP_NAMES.items()))

    def group_counts() -> dict[str, int]:
        return {k: len(core.verbs_for(k)) for k in GROUP_NAMES}

    @app.get("/revision")
    def revision_menu() -> str:
        return render_template(
            "groups.html", title="Révision", heading="Choisis un groupe de révision",
            intro="Chaque fiche présente 10 verbes à apprendre, avec la prononciation. Aucun compte nécessaire.",
            groups=list(GROUP_NAMES.items()), counts=group_counts(), total=len(VERBS),
            action="/revision", action_post=False, cta="",
        )

    @app.get("/revision/<key>")
    def revision(key: str) -> Response | str:
        if key not in GROUP_NAMES and key not in (ALL_GROUPS, HARD_GROUP):
            abort(404)
        uid = None
        if key == HARD_GROUP or current_uid():
            auth = require_user()
            if key == HARD_GROUP and auth is None:
                return login_wall("Verbes à revoir", t("Connecte-toi pour réviser tes verbes à revoir.", "Log in to study your verbs to review."))
            uid = auth[0] if auth else None
        batch = call(svc_revision(uid, key))
        if batch is None:
            flash(t("Tu n'as aucun verbe à revoir pour le moment. Bravo !", "No verbs to review right now. Well done!"), "info")
            return redirect("/difficiles")
        return render_template(
            "revision.html", title=core.group_title(key), group=key, group_name=core.group_title(key),
            batch=batch, bases=",".join(v["base"] for v in batch),
        )

    @app.get("/difficiles")
    def hard() -> str:
        auth = require_user()
        weak = on_loop(svc_weak, auth[0]) if auth else []
        return render_template("hard.html", title="Verbes à revoir", weak=weak)

    @app.get("/classement")
    @app.get("/classement/semaine")
    def board() -> str:
        weekly = request.path.endswith("/semaine")
        return render_template("board.html", title="Classement", weekly=weekly, **on_loop(svc_board, weekly))

    @app.get("/stats")
    def stats() -> Response | str:
        auth = require_user()
        if auth is None:
            return login_wall("Mes statistiques", t("Connecte-toi pour voir ta progression.", "Log in to see your progress."))
        data = on_loop(svc_stats, auth[0])
        return render_template("stats.html", title="Mes statistiques", s=data, days=data["days_text"])

    @app.get("/a-propos")
    def about() -> str:
        return render_template("about.html", title="À propos")

    @app.get("/aide")
    def help_page() -> str:
        return render_template("help.html", title="Aide")

    # ---- comptes -----------------------------------------------------------
    @app.route("/inscription", methods=["GET", "POST"])
    def register() -> Response | str:
        if current_uid() and require_user():
            return redirect("/")
        username = ""
        if request.method == "POST":
            username = clean_name(request.form.get("username", ""))
            password = request.form.get("password", "")
            ip = client_ip()
            error = None
            if request.form.get("website"):  # champ piège pour les robots
                error = t("Inscription refusée.", "Sign-up refused.")
            elif REGISTER_IP.blocked(ip):
                error = t("Trop d'inscriptions depuis cette connexion. Réessaie plus tard.", "Too many sign-ups from this connection. Try again later.")
            elif len(username) > MAX_NAME_LENGTH or not LOGIN_RE.match(username):
                error = t("Pseudo invalide : 3 à 24 caractères (lettres, chiffres, espace, point, tiret ou _).", "Invalid username: 3 to 24 characters (letters, digits, space, dot, hyphen or _).")
            elif not (MIN_PASSWORD <= len(password) <= MAX_PASSWORD):
                error = t(f"Le mot de passe doit contenir entre {MIN_PASSWORD} et {MAX_PASSWORD} caractères.", f"The password must be {MIN_PASSWORD} to {MAX_PASSWORD} characters long.")
            elif password != request.form.get("password2", ""):
                error = t("Les deux mots de passe ne correspondent pas.", "The two passwords do not match.")
            if error is None:
                REGISTER_IP.hit(ip)
                login = normalize_login(username)
                try:
                    pw_hash = call(hash_password(password))
                    uid = call(svc_register(login, username, pw_hash))
                except RuntimeError:
                    uid, error = None, t("Les inscriptions sont momentanément fermées.", "Sign-ups are temporarily closed.")
                else:
                    if uid is None:
                        error = t("Ce pseudo est déjà pris.", "This username is already taken.")
                if uid:
                    session.clear()
                    session.permanent = True
                    session["uid"], session["name"], session["csrf"] = uid, username, secrets.token_urlsafe(24)
                    session["pv"] = 0
                    flash(t("Bienvenue ! Ton compte est créé.", "Welcome! Your account is ready."), "ok")
                    return redirect("/")
            flash(error or "Erreur.", "err")
        return render_template("register.html", title="Inscription", username=username)

    @app.route("/connexion", methods=["GET", "POST"])
    def login() -> Response | str:
        nxt = safe_next(request.values.get("next"))
        username = ""
        if request.method == "POST":
            username = clean_name(request.form.get("username", ""))
            password = request.form.get("password", "")[:MAX_PASSWORD]
            ip, name_key = client_ip(), normalize_login(username)
            if LOGIN_FAIL_IP.blocked(ip) or LOGIN_FAIL_NAME.blocked(name_key):
                flash(t("Trop de tentatives. Réessaie dans quelques minutes.", "Too many attempts. Try again in a few minutes."), "err")
                return Response(render_template("login.html", title="Connexion", next=nxt, username=username), 429)
            found = call(svc_login_lookup(name_key))
            ok = call(verify_password(password, found[1] if found else None))
            if found and ok:
                LOGIN_FAIL_NAME.reset(name_key)
                session.clear()
                session.permanent = True
                session["uid"], session["name"], session["csrf"] = found[0], found[2], secrets.token_urlsafe(24)
                session["pv"] = found[3]
                return redirect(nxt)
            LOGIN_FAIL_IP.hit(ip)
            LOGIN_FAIL_NAME.hit(name_key)
            flash(t("Pseudo ou mot de passe incorrect.", "Wrong username or password."), "err")
        return render_template("login.html", title="Connexion", next=nxt, username=username)

    @app.route("/lier", methods=["GET", "POST"])
    def link_page() -> Response | str:
        auth = require_user()
        if auth is None:
            return login_wall("Lier mon compte Telegram", "Connecte-toi (ou crée un compte) avant de saisir le code reçu dans le bot.")
        uid = auth[0]
        linked = not uid.startswith("w_")
        if request.method == "POST" and not linked:
            ip = client_ip()
            if LINK_FAIL.blocked(uid) or LINK_FAIL.blocked(ip):
                flash("Trop d'essais. Réessaie dans quelques minutes.", "err")
                return Response(render_template("link.html", title="Lier mon compte", linked=False), 429)
            new_uid, error = call(svc_link(uid, request.form.get("code", "")[:20]))
            if new_uid is None:
                LINK_FAIL.hit(uid)
                LINK_FAIL.hit(ip)
                flash(error, "err")
            else:
                session["uid"] = new_uid
                kept = call(svc_profile(new_uid))
                session["pv"] = kept["pv"] if kept else 0
                flash("Comptes liés. Tes points du site et de Telegram sont maintenant fusionnés.", "ok")
                return redirect("/stats")
        return render_template("link.html", title="Lier mon compte", linked=linked)

    def _check_new_password(password: str, confirm: str) -> str | None:
        if not (MIN_PASSWORD <= len(password) <= MAX_PASSWORD):
            return t(f"Le mot de passe doit contenir entre {MIN_PASSWORD} et {MAX_PASSWORD} caractères.", f"The password must be {MIN_PASSWORD} to {MAX_PASSWORD} characters long.")
        if password != confirm:
            return t("Les deux mots de passe ne correspondent pas.", "The two passwords do not match.")
        return None

    @app.route("/mot-de-passe", methods=["GET", "POST"])
    def forgot_password() -> Response | str:
        username = ""
        if request.method == "POST":
            username = clean_name(request.form.get("username", ""))
            ip, name_key = client_ip(), normalize_login(username)
            if RESET_FAIL_IP.blocked(ip) or RESET_FAIL_NAME.blocked(name_key):
                flash("Trop d'essais. Réessaie dans quelques minutes.", "err")
                return Response(render_template("reset.html", title="Mot de passe oublié", username=username), 429)
            error = _check_new_password(request.form.get("password", ""), request.form.get("password2", ""))
            if error is None:
                error = call(svc_reset_password(name_key, request.form.get("code", "")[:20], request.form.get("password", "")))
                if error is not None:
                    RESET_FAIL_IP.hit(ip)
                    RESET_FAIL_NAME.hit(name_key)
            if error is None:
                RESET_FAIL_NAME.reset(name_key)
                flash("Mot de passe modifié. Tu peux te connecter.", "ok")
                return redirect("/connexion")
            flash(error, "err")
        return render_template("reset.html", title="Mot de passe oublié", username=username)

    @app.route("/compte", methods=["GET", "POST"])
    def account() -> Response | str:
        auth = require_user()
        if auth is None:
            return login_wall("Mon compte", "Connecte-toi pour modifier ton mot de passe.")
        uid = auth[0]
        if request.method == "POST":
            if PASSWORD_FAIL.blocked(uid):
                flash("Trop d'essais. Réessaie dans quelques minutes.", "err")
                return Response(render_template("account.html", title="Mon compte"), 429)
            error = _check_new_password(request.form.get("password", ""), request.form.get("password2", ""))
            if error is None:
                version, error = call(svc_change_password(uid, request.form.get("current", "")[:MAX_PASSWORD], request.form.get("password", "")))
                if version is not None:
                    session["pv"] = version
                    PASSWORD_FAIL.reset(uid)
                    flash("Mot de passe modifié. Les autres appareils connectés à ce compte ont été déconnectés.", "ok")
                    return redirect("/compte")
                PASSWORD_FAIL.hit(uid)
            flash(error, "err")
        return render_template("account.html", title="Mon compte")

    @app.post("/deconnexion")
    def logout() -> Response:
        session.clear()
        return redirect("/")

    @app.post("/compte/pseudo")
    def rename() -> Response:
        auth = require_user()
        if auth is None:
            return login_wall("Mon compte", "Connecte-toi pour modifier ton mot de passe.")
        uid = auth[0]
        name = clean_name(request.form.get("username", ""))
        if PASSWORD_FAIL.blocked(uid):
            flash("Trop d'essais. Réessaie dans quelques minutes.", "err")
        elif len(name) > MAX_NAME_LENGTH or not LOGIN_RE.match(name):
            flash("Pseudo invalide : 3 à 24 caractères (lettres, chiffres, espace, point, tiret ou _).", "err")
        else:
            error = call(svc_rename(uid, request.form.get("current", "")[:MAX_PASSWORD], normalize_login(name), name))
            if error:
                PASSWORD_FAIL.hit(uid)
                flash(error, "err")
            else:
                PASSWORD_FAIL.reset(uid)
                flash("Pseudo modifié. Utilise-le à ta prochaine connexion.", "ok")
        return redirect("/compte")

    # ---- examen ------------------------------------------------------------
    @app.get("/examen")
    def exam_menu() -> Response | str:
        auth = require_user()
        if auth is None:
            return login_wall("Examen", "Connecte-toi pour passer un examen noté sur 20 et gagner des points.")
        return render_template(
            "groups.html", title="Examen", heading="Choisis ton examen",
            intro=EXAM_INTRO,
            groups=list(GROUP_NAMES.items()), counts=group_counts(), total=len(VERBS),
            action="/examen/demarrer", action_post=True, cta="Commencer",
        )

    @app.post("/examen/demarrer")
    def exam_start() -> Response:
        auth = require_user()
        if auth is None:
            return login_wall("Examen", "Connecte-toi pour passer un examen.")
        group = request.form.get("group", "")
        if group not in GROUP_NAMES and group not in (ALL_GROUPS, HARD_GROUP):
            abort(400)
        old = session.get("exam")
        if old:
            on_loop(svc_abandon, auth[0], old)
        token = call(svc_start_exam(auth[0], group))
        if token is None:
            flash(t("Tu n'as aucun verbe à revoir pour le moment. Bravo !", "No verbs to review right now. Well done!"), "info")
            return redirect("/difficiles")
        session["exam"] = token
        return redirect("/examen/question")

    @app.get("/examen/question")
    def exam_question() -> Response | str:
        auth = require_user()
        if auth is None:
            return login_wall("Examen", "Connecte-toi pour passer un examen.")
        state = on_loop(svc_exam_state, auth[0], session.get("exam"))
        if state is None:
            return redirect("/examen")
        if state["state"] == "finished":
            return render_template("exam_result.html", title="Résultat", o=state["result"], fb=state["feedback"])
        return render_template(
            "exam_question.html", title="Examen", error=None, values=["", "", ""], fb=state.pop("feedback"), **state
        )

    @app.get("/examen/resultat")
    def exam_result() -> Response | str:
        auth = require_user()
        if auth is None:
            return login_wall("Examen", "Connecte-toi pour voir ton résultat.")
        state = on_loop(svc_exam_state, auth[0], session.get("exam"))
        if state is None or state["state"] != "finished":
            return redirect("/examen/question" if state else "/examen")
        return render_template("exam_result.html", title="Résultat", o=state["result"], fb=state["feedback"])

    def _index() -> int:
        try:
            return int(request.form.get("q", ""))
        except ValueError:
            abort(400)

    @app.post("/examen/repondre")
    def exam_answer() -> Response | str:
        auth = require_user()
        if auth is None:
            return login_wall("Examen", "Connecte-toi pour passer un examen.")
        index = _index()
        values = [request.form.get(f"a{i}", "").strip()[:60] for i in (1, 2, 3)]
        if not all(values):
            state = on_loop(svc_exam_state, auth[0], session.get("exam"))
            if state is None or state["state"] != "question" or state["index"] != index:
                return redirect("/examen/question")
            return render_template(
                "exam_question.html", title="Examen", error="Remplis les trois cases.", values=values,
                fb=state.pop("feedback"), **state,
            )
        outcome = call(svc_answer(auth[0], session.get("exam"), index, values))
        if outcome == "none":
            return redirect("/examen")
        return redirect("/examen/resultat" if outcome == "done" else "/examen/question")

    @app.post("/examen/passer")
    def exam_skip() -> Response:
        auth = require_user()
        if auth is None:
            return login_wall("Examen", "Connecte-toi pour passer un examen.")
        outcome = call(svc_skip(auth[0], session.get("exam"), _index()))
        if outcome == "none":
            return redirect("/examen")
        return redirect("/examen/resultat" if outcome == "done" else "/examen/question")

    @app.post("/examen/abandonner")
    def exam_abandon() -> Response:
        auth = require_user()
        if auth:
            on_loop(svc_abandon, auth[0], session.pop("exam", None))
            flash("Examen abandonné. Tes statistiques sont conservées.", "info")
        return redirect("/examen")

    # ---- voix --------------------------------------------------------------
    def audio_response(text: str, slow: bool, voice: str | None) -> Response:
        ip = client_ip()
        if VOICE_IP.blocked(ip):
            return Response("Trop de demandes audio.", 429)
        VOICE_IP.hit(ip)
        try:
            audio = call(core.synthesize(text, slow, voice), timeout=70)
        except Exception as exc:
            logger.warning("Voix du site indisponible : %r", exc)
            return Response("Voix indisponible.", 503)
        resp = Response(audio, mimetype="audio/mpeg")
        resp.headers["Cache-Control"] = "private, no-store"
        return resp

    @app.get("/voix/revision")
    def voice_revision() -> Response:
        bases = [b for b in request.args.get("v", "").split(",") if b]
        if not bases or len(bases) > 10 or any(b not in VERB_INDEX for b in bases):
            abort(400)
        text = core.revision_voice_text([VERB_INDEX[b] for b in bases])
        return audio_response(text, request.args.get("slow") == "1", None)

    @app.get("/voix/examen")
    def voice_exam() -> Response:
        uid = current_uid()
        if uid is None:
            abort(401)
        try:
            index = int(request.args.get("q", ""))
        except ValueError:
            abort(400)
        target = on_loop(svc_exam_voice, uid, session.get("exam"), index)
        if target is None:
            abort(404)
        text, voice = target
        return audio_response(text, request.args.get("slow") == "1", voice)

    # ---- erreurs -----------------------------------------------------------
    messages = {
        400: "Requête invalide.", 401: "Connexion requise.", 403: "Action refusée (session expirée ?). Recharge la page.",
        404: "Page introuvable.", 405: "Méthode non autorisée.", 413: "Requête trop volumineuse.",
        429: "Trop de requêtes, réessaie dans un instant.", 500: "Erreur du serveur. Réessaie dans un instant.",
        503: "Service momentanément indisponible.",
    }

    def handle(exc: Exception) -> Response:
        code = getattr(exc, "code", 500)
        if code == 500 or not isinstance(getattr(exc, "code", None), int):
            logger.error("Erreur du site", exc_info=exc)
            code = 500
        with contextlib.suppress(Exception):
            return Response(render_template("error.html", title=str(code), code=code, message=messages.get(code, "Erreur.")), code)
        return Response(messages.get(code, "Erreur."), code)

    for code in messages:
        app.register_error_handler(code, handle)
    app.register_error_handler(Exception, handle)

    return app


app = create_app()


# ============================================================================
# Serveur HTTP intégré (dans un thread, à côté du bot)
# ============================================================================


def start_server(loop: asyncio.AbstractEventLoop, host: str = "0.0.0.0", port: int | None = None) -> Any:
    global LOOP
    LOOP = loop
    port = port if port is not None else int(os.getenv("PORT", "10000"))
    server = make_server(host, port, app, threaded=True)
    thread = threading.Thread(target=server.serve_forever, name="web", daemon=True)
    thread.start()
    logger.info("Site web démarré sur le port %d.", server.server_port)
    return server


def stop_server(server: Any) -> None:
    with contextlib.suppress(Exception):
        server.shutdown()
        server.server_close()