"""
COACH ENGLISH PRO MAX V5.1 - RENDER / H24
"""
from __future__ import annotations
import json, logging, os, random, re, tempfile, threading, unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import Application, ApplicationBuilder, CallbackQueryHandler, CommandHandler, ContextTypes, MessageHandler, filters

logging.basicConfig(format="%(asctime)s | %(levelname)s | %(name)s | %(message)s", level=os.getenv("LOG_LEVEL", "INFO").upper())
logger = logging.getLogger("coach_english")
TOKEN = os.getenv("BOT_TOKEN", "").strip()
DATA_FILE = Path(os.getenv("DATA_FILE", "user_data.json"))
DATA_LOCK = threading.RLock()
QUIZ_SIZE = 10
LEADERBOARD_SIZE = 10

VERBS: list[dict[str, Any]] = [
    {"base":"cut","past":"cut","pp":["cut"],"fr":"couper","group":"1"},
    {"base":"put","past":"put","pp":["put"],"fr":"mettre","group":"1"},
    {"base":"read","past":"read","pp":["read"],"fr":"lire","group":"1"},
    {"base":"cost","past":"cost","pp":["cost"],"fr":"coûter","group":"1"},
    {"base":"hit","past":"hit","pp":["hit"],"fr":"frapper","group":"1"},
    {"base":"shut","past":"shut","pp":["shut"],"fr":"fermer","group":"1"},
    {"base":"set","past":"set","pp":["set"],"fr":"placer","group":"1"},
    {"base":"hurt","past":"hurt","pp":["hurt"],"fr":"blesser","group":"1"},
    {"base":"let","past":"let","pp":["let"],"fr":"laisser","group":"1"},
    {"base":"burst","past":"burst","pp":["burst"],"fr":"éclater","group":"1"},
    {"base":"bring","past":"brought","pp":["brought"],"fr":"apporter","group":"2"},
    {"base":"buy","past":"bought","pp":["bought"],"fr":"acheter","group":"2"},
    {"base":"catch","past":"caught","pp":["caught"],"fr":"attraper","group":"2"},
    {"base":"teach","past":"taught","pp":["taught"],"fr":"enseigner","group":"2"},
    {"base":"think","past":"thought","pp":["thought"],"fr":"penser","group":"2"},
    {"base":"say","past":"said","pp":["said"],"fr":"dire","group":"2"},
    {"base":"tell","past":"told","pp":["told"],"fr":"raconter","group":"2"},
    {"base":"make","past":"made","pp":["made"],"fr":"faire","group":"2"},
    {"base":"find","past":"found","pp":["found"],"fr":"trouver","group":"2"},
    {"base":"leave","past":"left","pp":["left"],"fr":"quitter","group":"2"},
    {"base":"meet","past":"met","pp":["met"],"fr":"rencontrer","group":"2"},
    {"base":"sell","past":"sold","pp":["sold"],"fr":"vendre","group":"2"},
    {"base":"send","past":"sent","pp":["sent"],"fr":"envoyer","group":"2"},
    {"base":"spend","past":"spent","pp":["spent"],"fr":"dépenser","group":"2"},
    {"base":"build","past":"built","pp":["built"],"fr":"construire","group":"2"},
    {"base":"lend","past":"lent","pp":["lent"],"fr":"prêter","group":"2"},
    {"base":"lose","past":"lost","pp":["lost"],"fr":"perdre","group":"2"},
    {"base":"shoot","past":"shot","pp":["shot"],"fr":"tirer","group":"2"},
    {"base":"sit","past":"sat","pp":["sat"],"fr":"s'asseoir","group":"2"},
    {"base":"win","past":"won","pp":["won"],"fr":"gagner","group":"2"},
    {"base":"take","past":"took","pp":["taken"],"fr":"prendre","group":"3"},
    {"base":"speak","past":"spoke","pp":["spoken"],"fr":"parler","group":"3"},
    {"base":"write","past":"wrote","pp":["written"],"fr":"écrire","group":"3"},
    {"base":"eat","past":"ate","pp":["eaten"],"fr":"manger","group":"3"},
    {"base":"give","past":"gave","pp":["given"],"fr":"donner","group":"3"},
    {"base":"see","past":"saw","pp":["seen"],"fr":"voir","group":"3"},
    {"base":"drive","past":"drove","pp":["driven"],"fr":"conduire","group":"3"},
    {"base":"ride","past":"rode","pp":["ridden"],"fr":"monter","group":"3"},
    {"base":"rise","past":"rose","pp":["risen"],"fr":"se lever","group":"3"},
    {"base":"break","past":"broke","pp":["broken"],"fr":"casser","group":"3"},
    {"base":"choose","past":"chose","pp":["chosen"],"fr":"choisir","group":"3"},
    {"base":"freeze","past":"froze","pp":["frozen"],"fr":"geler","group":"3"},
    {"base":"forget","past":"forgot","pp":["forgotten"],"fr":"oublier","group":"3"},
    {"base":"hide","past":"hid","pp":["hidden"],"fr":"cacher","group":"3"},
    {"base":"steal","past":"stole","pp":["stolen"],"fr":"voler","group":"3"},
    {"base":"bear","past":"bore","pp":["borne","born"],"fr":"supporter / porter","group":"3"},
    {"base":"beat","past":"beat","pp":["beaten"],"fr":"battre","group":"3"},
    {"base":"bite","past":"bit","pp":["bitten"],"fr":"mordre","group":"3"},
    {"base":"fall","past":"fell","pp":["fallen"],"fr":"tomber","group":"3"},
    {"base":"wake","past":"woke","pp":["woken"],"fr":"se réveiller","group":"3"},
    {"base":"sing","past":"sang","pp":["sung"],"fr":"chanter","group":"4"},
    {"base":"swim","past":"swam","pp":["swum"],"fr":"nager","group":"4"},
    {"base":"begin","past":"began","pp":["begun"],"fr":"commencer","group":"4"},
    {"base":"drink","past":"drank","pp":["drunk"],"fr":"boire","group":"4"},
    {"base":"ring","past":"rang","pp":["rung"],"fr":"sonner","group":"4"},
    {"base":"sink","past":"sank","pp":["sunk"],"fr":"couler","group":"4"},
    {"base":"run","past":"ran","pp":["run"],"fr":"courir","group":"5"},
    {"base":"come","past":"came","pp":["come"],"fr":"venir","group":"5"},
    {"base":"go","past":"went","pp":["gone"],"fr":"aller","group":"5"},
    {"base":"be","past":"was/were","pp":["been"],"fr":"être","group":"5"},
    {"base":"do","past":"did","pp":["done"],"fr":"faire","group":"5"},
    {"base":"have","past":"had","pp":["had"],"fr":"avoir","group":"5"},
    {"base":"get","past":"got","pp":["got","gotten"],"fr":"obtenir","group":"5"},
    {"base":"know","past":"knew","pp":["known"],"fr":"savoir / connaître","group":"5"},
    {"base":"throw","past":"threw","pp":["thrown"],"fr":"jeter","group":"5"},
    {"base":"fly","past":"flew","pp":["flown"],"fr":"voler","group":"5"},
    {"base":"grow","past":"grew","pp":["grown"],"fr":"grandir","group":"5"},
    {"base":"awake","past":"awoke","pp":["awoken"],"fr":"se réveiller","group":"5"},
    {"base":"become","past":"became","pp":["become"],"fr":"devenir","group":"5"},
]
GROUP_NAMES = {"1":"1️⃣ Forme identique (base = past = participe)","2":"2️⃣ Passé = participe passé","3":"3️⃣ Participes passés en -EN","4":"4️⃣ Modèle I – A – U","5":"5️⃣ Autres verbes irréguliers"}

def _empty_user():
    return {"display_name":"","username":"","seen_rev":{},"seen_exam":{},"best":0,"total_exams":0,"total_questions":0,"correct_answers":0,"points":0,"last_score":0,"created_at":datetime.now(timezone.utc).isoformat()}
def load_data():
    if not DATA_FILE.exists(): return {}
    try:
        c=json.loads(DATA_FILE.read_text(encoding="utf-8")); return c if isinstance(c,dict) else {}
    except: return {}
DB = load_data()
def save_data():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_LOCK:
        fd, tmp = tempfile.mkstemp(prefix=".user_", suffix=".tmp", dir=str(DATA_FILE.parent))
        try:
            with os.fdopen(fd,"w",encoding="utf-8") as s: json.dump(DB,s,ensure_ascii=False,indent=2); s.flush(); os.fsync(s.fileno())
            os.replace(tmp, DATA_FILE)
        except:
            try: os.unlink(tmp)
            except: pass
            raise
def get_user(uid):
    uid=str(uid)
    with DATA_LOCK:
        if uid not in DB or not isinstance(DB[uid],dict): DB[uid]=_empty_user()
        for k,v in _empty_user().items(): DB[uid].setdefault(k,v)
        return DB[uid]
def update_profile(tg_user, save=False):
    user=get_user(tg_user.id); changed=False
    if (tg_user.username or "")!=user.get("username"): user["username"]=tg_user.username or ""; changed=True
    if not user.get("display_name"): user["display_name"]=(tg_user.first_name or "Apprenant")[:24]; changed=True
    if changed and save: save_data()
    return user
def normalize(v):
    v=v.strip().lower().replace("’","'").replace("‘","'")
    v=unicodedata.normalize("NFD",v); v="".join(c for c in v if unicodedata.category(c)!="Mn"); return " ".join(v.split())
def accepted_forms(v): return {normalize(x) for x in v.split("/") if normalize(x)}
def accepts(u,c):
    vals=c if isinstance(c,list) else [c]; exp=set()
    for val in vals: exp.update(accepted_forms(val))
    return normalize(u) in exp
def accepts_fr(u,c): return normalize(u) in accepted_forms(c)
def display_pp(v): return "/".join(v["pp"])
def split_answer(raw): return [p.strip() for p in re.split(r"[-,;\n]+", raw.strip()) if p.strip()]
def escape_md(t): return re.sub(r"([_*\[\]()~`>#+\-=|{}.!])", r"\\\1", t)
def normalize_group_key(k): return "ALL" if k.strip().upper()=="ALL" else k.strip().upper()
def main_keyboard():
    return InlineKeyboardMarkup([[InlineKeyboardButton("📚 Révision / Revision", callback_data="revision")],[InlineKeyboardButton("📝 Examen / Exam", callback_data="examen")],[InlineKeyboardButton("📊 Mes statistiques / My stats", callback_data="stats")],[InlineKeyboardButton("🏆 Classement / Leaderboard", callback_data="leaderboard")],[InlineKeyboardButton("❓ Aide / Help", callback_data="help")]])
def group_keyboard(prefix, include_all=False):
    rows=[[InlineKeyboardButton(GROUP_NAMES[k], callback_data=f"{prefix}_{k}")] for k in GROUP_NAMES]
    if include_all: rows.append([InlineKeyboardButton("🎲 Tous les verbes / All verbs", callback_data=f"{prefix}_ALL")])
    rows.append([InlineKeyboardButton("🏠 Menu principal", callback_data="home")]); return InlineKeyboardMarkup(rows)
def back_keyboard(dest="home"): return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Retour", callback_data=dest)]])
async def show_home(target, context, edit=False):
    for k in ("pool","index","score","q","current","mode","total"): context.user_data.pop(k,None)
    msg="👋 *Bienvenue dans Coach English PRO MAX !*\n\nTon coach bilingue pour maîtriser les verbes irréguliers.\n\n📚 *Révision* : apprendre par groupes\n📝 *Examen* : tester ton niveau et obtenir une note sur 20\n📊 *Statistiques* : suivre tes progrès\n🏆 *Classement* : comparer les points des apprenants\n\nChoose an option below and let's learn!"
    if edit: await target.edit_message_text(msg, parse_mode=ParseMode.MARKDOWN, reply_markup=main_keyboard())
    else: await target.reply_text(msg, parse_mode=ParseMode.MARKDOWN, reply_markup=main_keyboard())
async def start(update, context): update_profile(update.effective_user, save=True); await show_home(update.effective_message, context)
async def help_command(update, context): await update.effective_message.reply_text("❓ *AIDE / HELP*\n\n/start — Menu principal\n/stats — Tes statistiques\n/leaderboard — Classement\n/name TonPseudo — Modifier ton nom\n/cancel — Annuler un examen\n/help — Aide\n\nSi le bot affiche GO : `went - gone - aller`\nSi le bot affiche ALLER : `go - went - gone`\n\nTu peux aussi envoyer 1, 2, 3, 4 ou 5 pour réviser.", parse_mode=ParseMode.MARKDOWN)
async def cancel_command(update, context):
    for k in ("pool","index","score","q","current","mode","total"): context.user_data.pop(k,None)
    await update.effective_message.reply_text("✅ Exercice annulé. Tes statistiques sont conservées.")
async def stats_command(update, context):
    user=update_profile(update.effective_user, save=True); total=int(user["total_questions"]); correct=int(user["correct_answers"]); acc=round(correct/total*100) if total else 0
    await update.effective_message.reply_text(f"📊 *TES STATISTIQUES*\n\n🏆 Meilleure note : *{user['best']}/20*\n📝 Examens : *{user['total_exams']}*\n✅ Bonnes réponses : *{correct}/{total}*\n🎯 Précision : *{acc}%*\n⭐ Points : *{user['points']}*\n📌 Dernière note : *{user['last_score']}/20*", parse_mode=ParseMode.MARKDOWN)
async def leaderboard_command(update, context): await send_leaderboard(update.effective_message)
async def name_command(update, context):
    new=" ".join(context.args).strip()
    if not new: await update.effective_message.reply_text("Utilisation : /name TonPseudo"); return
    if len(new)>24: await update.effective_message.reply_text("Ton pseudo doit contenir 24 caractères maximum."); return
    user=update_profile(update.effective_user); user["display_name"]=new; save_data(); await update.effective_message.reply_text(f"✅ Ton nom public est maintenant : {escape_md(new)}")
async def send_leaderboard(message):
    ranked=[]
    for uid,data in DB.items():
        if not isinstance(data,dict): continue
        pts=int(data.get("points",0) or 0)
        if pts>0: ranked.append((pts,int(data.get("best",0)),int(data.get("total_exams",0)),data.get("display_name") or data.get("username") or "Apprenant"))
    ranked.sort(key=lambda r:(r[0],r[1],r[2]), reverse=True)
    if not ranked: await message.reply_text("🏆 Le classement est encore vide. Termine un examen pour gagner des points !"); return
    lines=["🏆 *TOP DES APPRENANTS*\n"]; medals=["🥇","🥈","🥉"]
    for i,(pts,best,exams,name) in enumerate(ranked[:LEADERBOARD_SIZE]): lines.append(f"{medals[i] if i<3 else f'{i+1}.'} *{escape_md(name)}* — {pts} pts | record {best}/20 | {exams} examens")
    lines.append("\n⭐ 10 points par bonne réponse."); await message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN)
def get_revision_batch(uid,gk,size=10):
    gk=normalize_group_key(gk); user=get_user(uid); verbs=[v for v in VERBS if gk=="ALL" or v["group"]==gk]; seen=set(user["seen_rev"].get(gk,[])); rem=[v for v in verbs if v["base"] not in seen]
    if len(rem)<min(3,len(verbs)): seen.clear(); rem=verbs.copy()
    random.shuffle(rem); batch=rem[:size]; user["seen_rev"][gk]=list(seen.union(v["base"] for v in batch)); save_data(); return batch
async def send_revision(message,uid,gk):
    gk=normalize_group_key(gk); batch=get_revision_batch(uid,gk); title="Tous les verbes" if gk=="ALL" else GROUP_NAMES[gk]
    lines=[f"📚 *{escape_md(title)}*","","Base — Past — Past participle — Français",""]
    for v in batch: lines.append(f"• *{escape_md(v['base'])}* — {escape_md(v['past'])} — {escape_md(display_pp(v))} — {escape_md(v['fr'])}")
    lines.extend(["","👉 Appuie encore sur le même groupe pour découvrir d'autres verbes."]); await message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN, reply_markup=back_keyboard("revision"))
def get_exam_pool(uid,gk):
    gk=normalize_group_key(gk); user=get_user(uid); verbs=[v for v in VERBS if gk=="ALL" or v["group"]==gk]; seen=set(user["seen_exam"].get(gk,[])); rem=[v for v in verbs if v["base"] not in seen]
    if len(rem)<min(5,len(verbs)): seen.clear(); rem=verbs.copy()
    random.shuffle(rem); pool=rem[:min(QUIZ_SIZE,len(rem))]; user["seen_exam"][gk]=list(seen.union(v["base"] for v in pool)); save_data(); return pool
def answer_is_correct(parts,verb,mode):
    if len(parts)!=3: return False
    if mode=="base": return accepts(parts[0],verb["past"]) and accepts(parts[1],verb["pp"]) and accepts_fr(parts[2],verb["fr"])
    return normalize(parts[0])==normalize(verb["base"]) and accepts(parts[1],verb["past"]) and accepts(parts[2],verb["pp"])
def correct_answer_text(verb,mode): return f"{verb['past']} — {display_pp(verb)} — {verb['fr']}" if mode=="base" else f"{verb['base']} — {verb['past']} — {display_pp(verb)}"
async def ask_question(message, context):
    pool=context.user_data["pool"]; verb=pool[context.user_data["index"]]; context.user_data["current"]=verb; mode=random.choice(["base","fr"]); context.user_data["mode"]=mode; num=context.user_data["q"]+1; total=context.user_data["total"]
    if mode=="base": prompt=f"📝 *Question {num}/{total}*\n\nVerbe : *{escape_md(verb['base'].upper())}*\n\nDonne : *Past — Past participle — Traduction*\nExemple : `went - gone - aller`"
    else:
        frd=verb['fr'].split("/")[0].strip(); prompt=f"📝 *Question {num}/{total}*\n\nTraduction : *{escape_md(frd.upper())}*\n\nDonne : *Base — Past — Past participle*\nExemple : `go - went - gone`"
    await message.reply_text(prompt, parse_mode=ParseMode.MARKDOWN)
async def finish_exam(update, context):
    score=int(context.user_data["score"]); total=int(context.user_data["total"]); mark=round(score/total*20) if total else 0; user=get_user(update.effective_user.id); user["total_exams"]+=1; user["last_score"]=mark; user["total_questions"]+=total; user["correct_answers"]+=score; user["points"]+=score*10; new=mark>int(user["best"])
    if new: user["best"]=mark
    save_data(); rec="🏆 *NOUVEAU RECORD !*" if new else f"🏆 Ton record : *{user['best']}/20*"
    await update.effective_message.reply_text(f"🏁 *EXAMEN TERMINÉ !*\n\n📊 Note : *{mark}/20*\n✅ Réponses : *{score}/{total}*\n⭐ Points : *{score*10}*\n{rec}\n\nContinue à t'entraîner !", parse_mode=ParseMode.MARKDOWN, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔄 Nouvel examen", callback_data="examen")],[InlineKeyboardButton("🏆 Classement", callback_data="leaderboard")],[InlineKeyboardButton("🏠 Menu principal", callback_data="home")]]))
    for k in ("pool","index","score","q","current","mode","total"): context.user_data.pop(k,None)
async def check_answer(update, context):
    raw=update.effective_message.text or ""
    if not raw.strip(): return
    uid=update.effective_user.id; update_profile(update.effective_user)
    if "current" not in context.user_data and raw.strip() in {"1","2","3","4","5"}: await send_revision(update.effective_message, uid, raw.strip()); return
    if "current" not in context.user_data: await update.effective_message.reply_text("Tape /start pour ouvrir le menu."); return
    parts=split_answer(raw)
    if len(parts)!=3: await update.effective_message.reply_text("⚠️ Il faut donner exactement 3 éléments séparés par des tirets.\nExemple : `went - gone - aller`", parse_mode=ParseMode.MARKDOWN); return
    verb=context.user_data["current"]; mode=context.user_data["mode"]; correct=answer_is_correct(parts, verb, mode)
    if correct: context.user_data["score"]+=1; await update.effective_message.reply_text("✅ Excellent ! +10 points")
    else: await update.effective_message.reply_text(f"❌ Pas tout à fait.\n✅ Réponse attendue : *{escape_md(correct_answer_text(verb, mode))}*", parse_mode=ParseMode.MARKDOWN)
    context.user_data["q"]+=1; context.user_data["index"]+=1
    if context.user_data["q"]>=context.user_data["total"]: await finish_exam(update, context)
    else: await ask_question(update.effective_message, context)
async def button_handler(update, context):
    query=update.callback_query; await query.answer(); uid=query.from_user.id; update_profile(query.from_user); data=query.data or ""
    if data=="home": await show_home(query, context, edit=True)
    elif data=="help": await query.edit_message_text("❓ *AIDE*\n\n/start : menu\n/stats : statistiques\n/leaderboard : classement\n/name TonPseudo : changer ton pseudo\n/cancel : arrêter un examen\n\nRéponds avec trois éléments séparés par des tirets.", parse_mode=ParseMode.MARKDOWN, reply_markup=back_keyboard())
    elif data=="revision": await query.edit_message_text("📚 *CHOISIS UN GROUPE DE RÉVISION*\n\nChaque fiche te présente des verbes à apprendre.", parse_mode=ParseMode.MARKDOWN, reply_markup=group_keyboard("rev", include_all=True))
    elif data.startswith("rev_"): await send_revision(query.message, uid, data.split("_",1)[1])
    elif data=="examen": await query.edit_message_text("📝 *CHOISIS TON EXAMEN*\n\nLes questions sont mélangées et ta note est calculée sur 20.", parse_mode=ParseMode.MARKDOWN, reply_markup=group_keyboard("exam", include_all=True))
    elif data.startswith("exam_"):
        pool=get_exam_pool(uid, data.split("_",1)[1])
        if not pool: await query.edit_message_text("Aucun verbe disponible.", reply_markup=back_keyboard()); return
        for k in ("pool","index","score","q","current","mode","total"): context.user_data.pop(k,None)
        context.user_data["pool"]=pool; context.user_data["index"]=0; context.user_data["score"]=0; context.user_data["q"]=0; context.user_data["total"]=len(pool)
        await query.edit_message_text("🚀 Examen lancé ! Réponds directement dans le chat."); await ask_question(query.message, context)
    elif data=="stats":
        user=get_user(uid); total=int(user["total_questions"]); correct=int(user["correct_answers"]); acc=round(correct/total*100) if total else 0
        await query.edit_message_text(f"📊 *TES STATISTIQUES*\n\n🏆 Record : *{user['best']}/20*\n📝 Examens : *{user['total_exams']}*\n✅ Réponses : *{correct}/{total}*\n🎯 Précision : *{acc}%*\n⭐ Points : *{user['points']}*", parse_mode=ParseMode.MARKDOWN, reply_markup=back_keyboard())
    elif data=="leaderboard": await send_leaderboard(query.message)
async def error_handler(update, context): logger.exception("Erreur", exc_info=context.error)

# --- Serveur web pour Render gratuit (Web Service) ---
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")
    def log_message(self, format, *args):
        return

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

def main():
    if not TOKEN: raise SystemExit("BOT_TOKEN manquant. Définis la variable d'environnement BOT_TOKEN.")
    app: Application = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start)); app.add_handler(CommandHandler("help", help_command)); app.add_handler(CommandHandler("stats", stats_command)); app.add_handler(CommandHandler("leaderboard", leaderboard_command)); app.add_handler(CommandHandler("name", name_command)); app.add_handler(CommandHandler("cancel", cancel_command)); app.add_handler(CallbackQueryHandler(button_handler)); app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_answer)); app.add_error_handler(error_handler)
    logger.info("Coach English PRO MAX V5.1 démarré.")
    keep_alive()
    app.run_polling(drop_pending_updates=True)
if __name__ == "__main__": main()