"""Gabarits Jinja du site. Les noms se terminent par .html : l'échappement automatique est actif."""

TEMPLATES: dict[str, str] = {}

TEMPLATES["base.html"] = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{% if title %}{{ title }} · {% endif %}{{ app_name }}</title>
<meta name="description" content="Apprends les {{ verb_count }} verbes irréguliers anglais : révision, examens notés sur 20, verbes difficiles et classements. Créé par {{ creator }}.">
<meta name="author" content="{{ creator }}">
<meta name="theme-color" content="#14213d">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/static/style.css?v={{ css_v }}">
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
 <div class="wrap">
  <a class="logo" href="/"><span class="dot">EN</span> {{ app_name }}</a>
  <nav class="menu" aria-label="Navigation principale">
   {% for href, label in nav %}<a href="{{ href }}"{% if path == href or (href != '/' and path.startswith(href + '/')) %} aria-current="page"{% endif %}>{{ label }}</a>{% endfor %}
  </nav>
  <div class="who">
   {% if user_name %}
    <span>👤 {{ user_name }}</span>
    <form method="post" action="/deconnexion"><input type="hidden" name="csrf" value="{{ csrf() }}"><button class="btn small ghost" style="color:inherit;border-color:rgba(255,255,255,.4)" type="submit">Quitter</button></form>
   {% else %}
    <a class="btn small accent" href="/connexion">Connexion</a>
   {% endif %}
  </div>
 </div>
</header>
<main class="wrap" id="contenu">
{% for category, message in get_flashed_messages(with_categories=true) %}<div class="flash {{ category }}" role="status">{{ message }}</div>{% endfor %}
{% block content %}{% endblock %}
</main>
<footer>
 <div class="wrap">
  <span>© {{ year }} {{ app_name }} · version {{ version }}</span>
  <span>Créé par <strong>{{ creator }}</strong></span>
  <span><a href="/a-propos">À propos</a> · <a href="/aide">Aide</a>{% if tg_link %} · <a href="{{ tg_link }}" rel="noopener">Bot Telegram</a>{% endif %}</span>
 </div>
</footer>
<script src="/static/app.js?v={{ js_v }}" defer></script>
</body>
</html>
"""

TEMPLATES["home.html"] = """{% extends "base.html" %}
{% block content %}
<section class="hero">
 <span class="tag">Verbes irréguliers</span>
 <h1>Maîtrise les {{ verb_count }} verbes irréguliers anglais.</h1>
 <p>Révise par groupes, passe des examens notés sur 20, retravaille tes erreurs et grimpe au classement. Le même programme que le bot Telegram, avec la même base de données : tes points sont les mêmes partout.</p>
 <div class="row">
  <a class="btn accent" href="/revision">📚 Commencer à réviser</a>
  {% if user_name %}<a class="btn ghost" style="color:#fff;border-color:rgba(255,255,255,.5)" href="/examen">📝 Passer un examen</a>
  {% else %}<a class="btn ghost" style="color:#fff;border-color:rgba(255,255,255,.5)" href="/inscription">Créer un compte gratuit</a>{% endif %}
 </div>
</section>
<div class="grid cols3" style="margin-bottom:18px">
 <div class="card stat"><b>{{ verb_count }}</b><span>verbes du livre</span></div>
 <div class="card stat"><b>{{ learners }}</b><span>apprenants actifs</span></div>
 <div class="card stat"><b>20</b><span>note maximale en examen</span></div>
</div>
<div class="grid cols2">
 <a class="card tile" href="/revision"><div class="ico">📚</div><h3>Révision</h3><p>Fiches de 10 verbes par groupe, avec la prononciation. Sans compte.</p></a>
 <a class="card tile" href="/verbes"><div class="ico">🔎</div><h3>Tous les verbes</h3><p>La liste complète, avec recherche et audio.</p></a>
 <a class="card tile" href="/examen"><div class="ico">📝</div><h3>Examen</h3><p>10 questions, note sur 20, 10 points par bonne réponse.</p></a>
 <a class="card tile" href="/difficiles"><div class="ico">🎯</div><h3>Verbes difficiles</h3><p>Tes erreurs reviennent ici jusqu'à ce que tu les maîtrises.</p></a>
 <a class="card tile" href="/classement"><div class="ico">🏆</div><h3>Classements</h3><p>Général et de la semaine, avec le vainqueur de la semaine dernière.</p></a>
 <a class="card tile" href="/stats"><div class="ico">📊</div><h3>Mes statistiques</h3><p>Précision, record, points et progression.</p></a>
</div>
{% if tg_link %}<div class="card row" style="justify-content:space-between"><div><h3 style="margin:0">📱 Aussi sur Telegram</h3><p class="muted" style="margin:0">Le même programme dans le bot, avec les mêmes points.</p></div><a class="btn accent" href="{{ tg_link }}" rel="noopener">Ouvrir le bot</a></div>{% endif %}
{% if can_link %}<div class="card row" style="justify-content:space-between"><div><h3 style="margin:0">🔗 Tu utilises déjà le bot ?</h3><p class="muted" style="margin:0">Lie ton compte pour fusionner tes points Telegram et ceux du site.</p></div><a class="btn" href="/lier">Lier mon compte</a></div>{% endif %}
<p class="center muted" style="margin-top:22px"><span class="credit">👨‍💻 Créé par {{ creator }}</span></p>
{% endblock %}
"""

TEMPLATES["verbs.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Tous les verbes</h1>
<form method="get" action="/verbes" class="card">
 <div class="grid cols2">
  <div class="field"><label for="q">Rechercher</label><input id="q" type="search" name="q" value="{{ q }}" maxlength="40" placeholder="go, aller, went…"></div>
  <div class="field"><label for="g">Groupe</label>
   <select id="g" name="g"><option value="">Tous</option>{% for key, name in groups %}<option value="{{ key }}"{% if g == key %} selected{% endif %}>{{ name }}</option>{% endfor %}</select></div>
 </div>
 <button class="btn" type="submit">Filtrer</button>
</form>
<p class="muted">{{ verbs|length }} verbe(s).</p>
<div class="card scroll">
<table class="verbs">
 <thead><tr><th scope="col">Base</th><th scope="col">Past</th><th scope="col">Past participle</th><th scope="col">Français</th><th scope="col"><span class="skip">Audio</span></th></tr></thead>
 <tbody>
 {% for v in verbs %}<tr><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td>{{ v.fr }}</td>
  <td><button class="speak" type="button" aria-label="Écouter {{ v.base }}" data-src="/voix/revision?v={{ v.base }}">🔊</button></td></tr>
 {% else %}<tr><td colspan="5" class="muted">Aucun verbe ne correspond.</td></tr>{% endfor %}
 </tbody>
</table>
</div>
{% endblock %}
"""

TEMPLATES["groups.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ heading }}</h1>
<p class="muted">{{ intro }}</p>
<div class="grid cols2">
{% for key, name in groups %}
 {% if action_post %}
 <form method="post" action="{{ action }}" class="card"><input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="{{ key }}">
  <h3>{{ name }}</h3><p class="muted small">{{ counts[key] }} verbes</p><button class="btn" type="submit">{{ cta }}</button></form>
 {% else %}
 <a class="card tile" href="{{ action }}/{{ key }}"><h3>{{ name }}</h3><p>{{ counts[key] }} verbes</p></a>
 {% endif %}
{% endfor %}
 {% if action_post %}
 <form method="post" action="{{ action }}" class="card"><input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="ALL">
  <h3>🎲 Tous les verbes</h3><p class="muted small">{{ total }} verbes</p><button class="btn accent" type="submit">{{ cta }}</button></form>
 {% else %}
 <a class="card tile" href="{{ action }}/ALL"><h3>🎲 Tous les verbes</h3><p>{{ total }} verbes</p></a>
 {% endif %}
</div>
{% endblock %}
"""

TEMPLATES["revision.html"] = """{% extends "base.html" %}
{% block content %}
<h1>📚 {{ group_name }}</h1>
{% if not user_name and group != 'HARD' %}<p class="flash info">Sans compte, les fiches sont tirées au hasard. <a href="/inscription">Crée un compte</a> pour ne jamais revoir les mêmes verbes avant d'avoir fait le tour du groupe.</p>{% endif %}
<div class="card scroll">
<table class="verbs">
 <thead><tr><th scope="col">Base</th><th scope="col">Past</th><th scope="col">Past participle</th><th scope="col">Français</th></tr></thead>
 <tbody>{% for v in batch %}<tr><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td>{{ v.fr }}</td></tr>{% endfor %}</tbody>
</table>
</div>
<div class="row">
 <button class="btn speak" type="button" data-src="/voix/revision?v={{ bases }}">🔊 Écouter ces verbes</button>
 <button class="btn ghost speak" type="button" data-src="/voix/revision?v={{ bases }}&slow=1">🐢 Lentement</button>
 {% if group != 'HARD' %}<a class="btn accent" href="/revision/{{ group }}">🔁 10 autres verbes</a>{% endif %}
 <a class="btn ghost" href="{{ '/difficiles' if group == 'HARD' else '/revision' }}">Retour</a>
</div>
{% endblock %}
"""

TEMPLATES["hard.html"] = """{% extends "base.html" %}
{% block content %}
<h1>🎯 Verbes difficiles</h1>
{% if not user_name %}
 <div class="card"><p>Les verbes que tu rates ou passes en examen sont mémorisés ici pour que tu les retravailles. Il faut un compte pour les suivre.</p>
 <a class="btn" href="/connexion?next=/difficiles">Se connecter</a> <a class="btn ghost" href="/inscription">Créer un compte</a></div>
{% elif not weak %}
 <div class="card"><p>Tu n'as aucun verbe difficile pour l'instant. Bravo ! Les verbes ratés ou passés en examen apparaîtront ici.</p><a class="btn" href="/examen">Passer un examen</a></div>
{% else %}
 <p>Tu as <strong>{{ weak|length }}</strong> verbe(s) à retravailler. Un verbe quitte la liste après 2 bonnes réponses.</p>
 <div class="card scroll"><table class="verbs">
  <thead><tr><th scope="col">Verbe</th><th scope="col">Past</th><th scope="col">Past participle</th><th scope="col">Français</th></tr></thead>
  <tbody>{% for v in weak %}<tr><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td>{{ v.fr }}</td></tr>{% endfor %}</tbody></table></div>
 <div class="row">
  <a class="btn" href="/revision/HARD">📚 Réviser</a>
  <form method="post" action="/examen/demarrer"><input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="HARD"><button class="btn accent" type="submit">📝 M'entraîner (sans points)</button></form>
 </div>
{% endif %}
{% endblock %}
"""

TEMPLATES["exam_question.html"] = """{% extends "base.html" %}
{% block content %}
{% if fb %}
 <div class="fb {{ fb.kind }}">{{ fb.text }}{% if fb.expected %}<small>Réponse attendue : {{ fb.expected }}</small>{% endif %}</div>
{% endif %}
{% if error %}<div class="flash err" role="alert">{{ error }}</div>{% endif %}
<div class="card">
 <div class="row" style="justify-content:space-between"><span class="pill">{{ 'Entraînement' if practice else 'Examen' }}</span><span class="muted">Question {{ number }}/{{ total }}</span></div>
 <div class="progress" aria-hidden="true"><i style="width:{{ percent }}%"></i></div>
 {% if mode == 'base' %}
  <p class="muted" style="margin:0">Verbe</p><div class="prompt">{{ word|upper }}</div>
  <p>Donne : <strong>Past — Past participle — Traduction</strong></p>
 {% else %}
  <p class="muted" style="margin:0">Traduction</p><div class="prompt">{{ word|upper }}</div>
  <p>Donne : <strong>Base — Past — Past participle</strong></p>
 {% endif %}
 <div class="row" style="margin-bottom:14px">
  <button class="btn small ghost speak" type="button" data-src="/voix/examen?q={{ index }}">🔊 Écouter</button>
  <button class="btn small ghost speak" type="button" data-src="/voix/examen?q={{ index }}&slow=1">🐢 Lentement</button>
 </div>
 <form method="post" action="/examen/repondre" autocomplete="off" autocapitalize="none" spellcheck="false">
  <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="q" value="{{ index }}">
  <div class="answers">
   {% for label in labels %}<div class="field"><label for="a{{ loop.index }}">{{ label }}</label>
    <input id="a{{ loop.index }}" name="a{{ loop.index }}" type="text" maxlength="60" required{% if loop.first %} data-autofocus{% endif %} value="{{ values[loop.index0] }}"></div>{% endfor %}
  </div>
  <div class="row"><button class="btn accent" type="submit">Valider</button></div>
 </form>
 <div class="row" style="margin-top:14px">
  <form method="post" action="/examen/passer"><input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="q" value="{{ index }}"><button class="btn small ghost" type="submit">⏭️ Passer</button></form>
  <form method="post" action="/examen/abandonner"><input type="hidden" name="csrf" value="{{ csrf() }}"><button class="btn small ghost" type="submit">Abandonner</button></form>
 </div>
</div>
{% endblock %}
"""

TEMPLATES["exam_result.html"] = """{% extends "base.html" %}
{% block content %}
{% if fb %}<div class="fb {{ fb.kind }}">{{ fb.text }}{% if fb.expected %}<small>Réponse attendue : {{ fb.expected }}</small>{% endif %}</div>{% endif %}
<div class="card center">
 {% if o.practice %}
  <h1>🎯 Entraînement terminé</h1>
  <p class="mark">{{ o.score }}/{{ o.total }}</p>
  <p>Verbes difficiles restants : <strong>{{ o.weak_left }}</strong></p>
  <p class="muted small">Cet entraînement ne compte ni dans les points ni dans le classement.</p>
  <a class="btn" href="/difficiles">Continuer</a>
 {% else %}
  <h1>🏁 Examen terminé</h1>
  <p class="mark">{{ o.mark }}/20</p>
  <p>Réponses : <strong>{{ o.score }}/{{ o.total }}</strong> · Points gagnés : <strong>{{ o.points }}</strong></p>
  <p>{% if o.new_record %}🏆 <strong>Nouveau record !</strong>{% else %}Ton record : <strong>{{ o.best }}/20</strong>{% endif %}</p>
  <div class="row" style="justify-content:center"><a class="btn accent" href="/examen">🔄 Nouvel examen</a><a class="btn ghost" href="/classement">🏆 Classement</a></div>
 {% endif %}
</div>
{% endblock %}
"""

TEMPLATES["login_required.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ heading }}</h1>
<div class="card"><p>{{ message }}</p>
 <div class="row"><a class="btn" href="/connexion?next={{ next|urlencode }}">Se connecter</a><a class="btn ghost" href="/inscription">Créer un compte gratuit</a></div></div>
{% endblock %}
"""

TEMPLATES["stats.html"] = """{% extends "base.html" %}
{% block content %}
<h1>📊 Mes statistiques</h1>
<div class="grid cols3">
 <div class="card stat"><b>{{ s.best }}/20</b><span>Meilleure note</span></div>
 <div class="card stat"><b>{{ s.last_score }}/20</b><span>Dernière note</span></div>
 <div class="card stat"><b>{{ s.exams }}</b><span>Examens</span></div>
 <div class="card stat"><b>{{ s.correct }}/{{ s.total }}</b><span>Bonnes réponses</span></div>
 <div class="card stat"><b>{{ s.accuracy }}%</b><span>Précision</span></div>
 <div class="card stat"><b>{{ s.points }}</b><span>Points au total</span></div>
 <div class="card stat"><b>{{ s.week_points }}</b><span>Points cette semaine</span></div>
 <div class="card stat"><b>{{ s.weak }}</b><span>Verbes difficiles</span></div>
</div>
{% if can_link %}<div class="card"><h3>🔗 Telegram</h3><p class="muted">Tu as aussi des points dans le bot ? Fusionne-les avec ce compte.</p><a class="btn" href="/lier">Lier mon compte Telegram</a></div>{% endif %}
<div class="card"><h3>Cette semaine</h3><p class="muted">{{ days }}</p><p class="small muted">La semaine se remet à zéro le lundi (00h UTC). Tes statistiques générales ne sont jamais remises à zéro.</p></div>
{% endblock %}
"""

TEMPLATES["board.html"] = """{% extends "base.html" %}
{% block content %}
<h1>🏆 Classement</h1>
<div class="tabs"><a href="/classement"{% if not weekly %} aria-current="page"{% endif %}>Général</a><a href="/classement/semaine"{% if weekly %} aria-current="page"{% endif %}>Cette semaine</a></div>
{% if weekly and winner %}<div class="flash info">🏅 Vainqueur de la semaine dernière : <strong>{{ winner[0] }}</strong> — {{ winner[1] }} pts</div>{% endif %}
<div class="card">
{% if rows %}
<table class="board">
 <tbody>{% for r in rows %}<tr><td class="rk">{{ ['🥇','🥈','🥉'][loop.index0] if loop.index0 < 3 else loop.index ~ '.' }}</td>
  <td><strong>{{ r.name }}</strong>{% if weekly %}<span class="days">{{ r.days_text }}</span>{% else %}<span class="days">record {{ r.best }}/20</span>{% endif %}</td>
  <td class="pt">{{ r.points }} pts</td></tr>{% endfor %}</tbody>
</table>
{% else %}<p class="muted">{{ 'Personne n\\'a encore marqué de points cette semaine.' if weekly else 'Le classement est encore vide.' }} Termine un examen pour l'ouvrir !</p>{% endif %}
</div>
<p class="muted small">{% if weekly %}Nouvelle semaine dans {{ days_left }} jour{{ 's' if days_left > 1 }} (lundi, 00h UTC). {% endif %}10 points par bonne réponse. Les apprenants du bot Telegram et du site sont classés ensemble.</p>
{% endblock %}
"""

TEMPLATES["about.html"] = """{% extends "base.html" %}
{% block content %}
<h1>À propos</h1>
<div class="card">
 <p><span class="credit">👨‍💻 Créé par {{ creator }}</span></p>
 <p><strong>{{ app_name }}</strong> (version {{ version }}) t'aide à apprendre les {{ verb_count }} verbes irréguliers anglais, d'après le livre <em>E.L.L – Grammar</em>, pages 45 à 51.</p>
 <p>Le site et le bot Telegram partagent la même base de données : un compte, les mêmes points, les mêmes classements et les mêmes verbes difficiles.</p>
 {% if tg_link %}<p><a class="btn accent" href="{{ tg_link }}" rel="noopener">Ouvrir le bot Telegram</a></p>{% endif %}
</div>
<div class="card"><h3>Confidentialité</h3>
 <p class="small">Le site ne garde que ton pseudo, ton mot de passe (chiffré, jamais lisible) et tes résultats. Ton pseudo apparaît publiquement dans les classements. Il n'y a ni e-mail, ni publicité, ni traceur.</p></div>
{% endblock %}
"""

TEMPLATES["help.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Aide</h1>
<div class="card"><h3>Sans compte</h3><p>Tu peux réviser, parcourir la liste des verbes et écouter la prononciation.</p>
<h3>Avec un compte (gratuit)</h3><p>Examens notés sur 20, verbes difficiles, statistiques, classements. Choisis un pseudo et un mot de passe d'au moins 8 caractères. Il n'y a pas d'e-mail : note bien ton mot de passe, il ne peut pas être récupéré.</p>
<h3>Format des réponses en examen</h3>
<p>Si le site affiche <strong>GO</strong> : écris <code>went</code>, <code>gone</code>, <code>aller</code> dans les trois cases.<br>Si le site affiche <strong>ALLER</strong> : écris <code>go</code>, <code>went</code>, <code>gone</code>.</p>
<p>Les accents et les majuscules ne comptent pas. 🔊 lit uniquement le mot affiché, jamais la réponse.</p>
<h3>Points</h3><p>10 points par bonne réponse. Les verbes ratés ou passés deviennent « difficiles » et quittent la liste après 2 bonnes réponses.</p>
<p class="muted small">Créé par {{ creator }}.</p></div>
{% endblock %}
"""

TEMPLATES["login.html"] = """{% extends "base.html" %}
{% block content %}
<div class="form-narrow"><h1>Connexion</h1>
<form method="post" action="/connexion" class="card">
 <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="next" value="{{ next }}">
 <div class="field"><label for="u">Pseudo</label><input id="u" name="username" type="text" maxlength="24" autocomplete="username" required data-autofocus value="{{ username }}"></div>
 <div class="field"><label for="p">Mot de passe</label><input id="p" name="password" type="password" maxlength="128" autocomplete="current-password" required></div>
 <button class="btn" type="submit">Se connecter</button>
</form>
<p class="center">Pas encore de compte ? <a href="/inscription">Inscris-toi</a></p></div>
{% endblock %}
"""

TEMPLATES["register.html"] = """{% extends "base.html" %}
{% block content %}
<div class="form-narrow"><h1>Créer un compte</h1>
<form method="post" action="/inscription" class="card">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="hp" aria-hidden="true"><label for="w">Ne pas remplir</label><input id="w" name="website" type="text" tabindex="-1" autocomplete="off"></div>
 <div class="field"><label for="u">Pseudo (3 à 24 caractères)</label><input id="u" name="username" type="text" minlength="3" maxlength="24" autocomplete="username" required data-autofocus value="{{ username }}"><p class="small muted">Il apparaîtra dans les classements.</p></div>
 <div class="field"><label for="p">Mot de passe (8 caractères minimum)</label><input id="p" name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <div class="field"><label for="p2">Confirmer le mot de passe</label><input id="p2" name="password2" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <button class="btn accent" type="submit">Créer mon compte</button>
 <p class="small muted">Sans e-mail : le mot de passe ne peut pas être récupéré, note-le bien.</p>
</form>
<p class="center">Déjà inscrit ? <a href="/connexion">Connecte-toi</a></p></div>
{% endblock %}
"""

TEMPLATES["error.html"] = """{% extends "base.html" %}
{% block content %}
<div class="card center"><h1>{{ code }}</h1><p>{{ message }}</p><a class="btn" href="/">Retour à l'accueil</a></div>
{% endblock %}
"""

TEMPLATES["link.html"] = """{% extends "base.html" %}
{% block content %}
<h1>🔗 Lier mon compte Telegram</h1>
{% if linked %}
<div class="card"><p>✅ Ton compte est déjà lié à Telegram : tes points sont les mêmes sur le site et dans le bot.</p><a class="btn" href="/stats">Mes statistiques</a></div>
{% else %}
<div class="card">
 <ol>
  <li>Dans le bot Telegram, tape <code>/lier</code> (ou touche « Lier mon compte au site »).</li>
  <li>Le bot te donne un code de 8 caractères, valable 10 minutes.</li>
  <li>Saisis-le ci-dessous.</li>
 </ol>
 <form method="post" action="/lier" autocomplete="off">
  <input type="hidden" name="csrf" value="{{ csrf() }}">
  <div class="field"><label for="code">Code du bot</label><input id="code" name="code" type="text" maxlength="12" placeholder="ABCD-EFGH" required data-autofocus></div>
  <button class="btn accent" type="submit">Lier mes comptes</button>
 </form>
 <p class="small muted">Tes points, records et verbes difficiles sont additionnés. Cette opération est définitive. Le pseudo Telegram est conservé pour le classement.</p>
 {% if tg_link %}<a class="btn ghost" href="{{ tg_link }}" rel="noopener">Ouvrir le bot</a>{% endif %}
</div>
{% endif %}
{% endblock %}
"""
