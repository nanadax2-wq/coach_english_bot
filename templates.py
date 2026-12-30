"""Gabarits Jinja du site. Les noms se terminent par .html : l'échappement automatique est actif."""

TEMPLATES: dict[str, str] = {}

TEMPLATES["base.html"] = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{% if title %}{{ title }} – {% endif %}{{ app_name }}</title>
<meta name="description" content="Les {{ verb_count }} verbes irréguliers anglais : révision, examens notés sur 20, verbes difficiles et classements. Créé par {{ creator }}.">
<meta name="author" content="{{ creator }}">
<meta name="copyright" content="© {{ year }} {{ creator }}">
<meta name="theme-color" content="#fbf8f2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#101827" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/static/style.css?v={{ css_v }}">
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
 <div class="wrap">
  <a class="logo" href="/">{{ app_name }}</a>
  <div class="who">
   {% if user_name %}
    <a href="/compte" style="color:var(--ink)">{{ user_name }}</a>
    <form method="post" action="/deconnexion"><input type="hidden" name="csrf" value="{{ csrf() }}"><button class="linkbtn" type="submit">Quitter</button></form>
   {% else %}
    <a href="/connexion">Connexion</a>
   {% endif %}
  </div>
  <nav class="menu" aria-label="Navigation principale">
   {% for href, label in nav %}<a href="{{ href }}"{% if path == href or path.startswith(href + '/') %} aria-current="page"{% endif %}>{{ label }}</a>{% endfor %}
  </nav>
 </div>
</header>
<main class="wrap" id="contenu">
{% for category, message in get_flashed_messages(with_categories=true) %}<div class="flash {{ category }}" role="status">{{ message }}</div>{% endfor %}
{% block content %}{% endblock %}
</main>
<footer>
 <div class="wrap">
  <span>© {{ year }} <strong>{{ creator }}</strong>. Tous droits réservés.</span>
  <a href="/a-propos">À propos</a>
  <a href="/aide">Aide</a>
  {% if tg_link %}<a href="{{ tg_link }}" rel="noopener">Bot Telegram</a>{% endif %}
  {% for label, url in contacts %}<a href="{{ url }}" rel="noopener noreferrer" target="_blank">{{ label }}</a>{% endfor %}
  <span>Version {{ version }}</span>
 </div>
</footer>
<script src="/static/app.js?v={{ js_v }}" defer></script>
</body>
</html>
"""

TEMPLATES["home.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Les {{ verb_count }} verbes irréguliers anglais, à réviser, écrire et écouter.</h1>
<p class="lede">Les verbes du livre <em>E.L.L – Grammar</em>, pages 45 à 51. Le même programme que le bot Telegram, avec la même base de données : tes points sont les mêmes partout.</p>

<section class="votd" aria-labelledby="votd-titre">
 <h2 class="votd-title" id="votd-titre"><span aria-hidden="true">★</span> Verbe du jour <span aria-hidden="true">★</span></h2>
 <div class="forms">
  <div class="form"><span class="word">{{ votd.base }}</span><span class="label">base</span></div>
  <div class="form"><span class="word">{{ fmt_past(votd) }}</span><span class="label">prétérit</span></div>
  <div class="form"><span class="word">{{ fmt_pp(votd) }}</span><span class="label">participe passé</span></div>
 </div>
 <p class="fr">{{ votd.fr }}</p>
 <button class="speak" type="button" data-src="/voix/revision?v={{ votd.base }}">écouter</button>
</section>

<div class="row">
 <a class="btn" href="/revision">Commencer à réviser</a>
 {% if user_name %}<a href="/examen">Passer un examen</a>{% else %}<a href="/inscription">Créer un compte gratuit</a>{% endif %}
</div>

<nav class="index" aria-label="Rubriques">
 <a class="item" href="/jeux"><span class="t">Jouer en apprenant</span><span class="d">Mémoire, vrai ou faux et lettres mélangées. Sans compte.</span></a>
 <a class="item" href="/revision"><span class="t">Révision</span><span class="d">Des fiches de 10 verbes par groupe, avec la prononciation. Sans compte.</span></a>
 <a class="item" href="/verbes"><span class="t">Tous les verbes</span><span class="d">La liste complète, avec recherche et audio.</span></a>
 <a class="item" href="/examen"><span class="t">Examen</span><span class="d">10 questions, une note sur 20, 10 points par bonne réponse.</span></a>
 <a class="item" href="/difficiles"><span class="t">Verbes difficiles</span><span class="d">Tes erreurs reviennent ici jusqu'à ce que tu les maîtrises.</span></a>
 <a class="item" href="/classement"><span class="t">Classement</span><span class="d">Général et de la semaine, avec le vainqueur de la semaine dernière.</span></a>
 <a class="item" href="/stats"><span class="t">Mes statistiques</span><span class="d">Précision, record et points.</span></a>
</nav>

{% if tg_link %}<div class="note"><p><strong>Aussi sur Telegram.</strong> Le même programme dans le bot, avec les mêmes points.</p><a href="{{ tg_link }}" rel="noopener">Ouvrir le bot</a></div>{% endif %}
{% if can_link %}<div class="note"><p><strong>Tu utilises déjà le bot ?</strong> Lie ton compte pour fusionner tes points Telegram et ceux du site.</p><a href="/lier">Lier mon compte</a></div>{% endif %}
<p class="muted">{{ learners }} apprenant{{ 's' if learners > 1 }} s'entraîne{{ 'nt' if learners > 1 }} ici et sur Telegram.</p>
<p class="signature">Conçu et développé par {{ creator }}.</p>
{% endblock %}
"""

TEMPLATES["verbs.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Tous les verbes</h1>
<form method="get" action="/verbes">
 <div class="cols">
  <div class="field"><label for="q">Rechercher</label><input id="q" type="search" name="q" value="{{ q }}" maxlength="40" placeholder="go, aller, went"></div>
  <div class="field"><label for="g">Groupe</label>
   <select id="g" name="g"><option value="">Tous</option>{% for key, name in groups %}<option value="{{ key }}"{% if g == key %} selected{% endif %}>{{ name }}</option>{% endfor %}</select></div>
 </div>
 <button class="btn small" type="submit">Filtrer</button>
</form>
<p class="muted" style="margin-top:18px">{{ verbs|length }} verbe(s)</p>
<div class="scroll">
<table class="verbs">
 <thead><tr><th scope="col">Base</th><th scope="col">Prétérit</th><th scope="col">Participe passé</th><th scope="col">Français</th><th scope="col"><span class="skip">Audio</span></th></tr></thead>
 <tbody>
 {% for v in verbs %}<tr><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td class="fr">{{ v.fr }}</td>
  <td class="right"><button class="speak" type="button" aria-label="Écouter {{ v.base }}" data-src="/voix/revision?v={{ v.base }}">écouter</button></td></tr>
 {% else %}<tr><td colspan="5" class="muted">Aucun verbe ne correspond.</td></tr>{% endfor %}
 </tbody>
</table>
</div>
{% endblock %}
"""

TEMPLATES["groups.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ heading }}</h1>
<p class="lede">{{ intro }}</p>
<div class="index">
{% for key, name in groups %}
 {% if action_post %}
 <form method="post" action="{{ action }}" class="item" style="display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 0;border-top:1px solid var(--rule)">
  <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="{{ key }}">
  <span><span class="t" style="display:block;font-family:var(--serif);font-size:1.25rem;font-weight:600">{{ name }}</span><span class="d muted">{{ counts[key] }} verbes</span></span>
  <button class="btn small" type="submit">{{ cta }}</button></form>
 {% else %}
 <a class="item" href="{{ action }}/{{ key }}"><span class="t">{{ name }}</span><span class="d">{{ counts[key] }} verbes</span></a>
 {% endif %}
{% endfor %}
 {% if action_post %}
 <form method="post" action="{{ action }}" class="item" style="display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)">
  <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="ALL">
  <span><span class="t">Tous les verbes</span><span class="d muted">{{ total }} verbes</span></span>
  <button class="btn small" type="submit">{{ cta }}</button></form>
 {% else %}
 <a class="item" href="{{ action }}/ALL"><span class="t">Tous les verbes</span><span class="d">{{ total }} verbes</span></a>
 {% endif %}
</div>
{% endblock %}
"""

TEMPLATES["revision.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ group_name }}</h1>
{% if not user_name and group != 'HARD' %}<div class="note"><p>Sans compte, les fiches sont tirées au hasard. <a href="/inscription">Crée un compte</a> pour ne jamais revoir les mêmes verbes avant d'avoir fait le tour du groupe.</p></div>{% endif %}
<button class="btn" type="button" data-play hidden>Remonter le temps avec ces verbes</button>
<section class="game" data-game hidden aria-live="polite">
 <div class="progress" aria-hidden="true"><i></i></div>
 {% include "mascot.html" %}
 <div class="one"><p class="word"></p><p class="fr muted"></p>
 <ol class="steps"><li>Aujourd'hui</li><li>Hier</li><li>Avec have</li></ol></div>
 <p class="q"></p>
 <div class="choices"></div>
 <p class="msg"></p>
 <button class="btn" type="button" data-next hidden>Continuer</button>
</section>
<div class="scroll" data-list>
<table class="verbs">
 <thead><tr><th scope="col">Base</th><th scope="col">Prétérit</th><th scope="col">Participe passé</th><th scope="col">Français</th></tr></thead>
 <tbody>{% for v in batch %}<tr data-base="{{ v.base }}" data-fr="{{ v.fr }}" data-past="{{ fmt_past(v) }}" data-pp="{{ fmt_pp(v) }}"><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td class="fr">{{ v.fr }}</td></tr>{% endfor %}</tbody>
</table>
</div>
<div class="row">
 <button class="btn speak" type="button" data-src="/voix/revision?v={{ bases }}" >Écouter ces verbes</button>
 <button class="speak" type="button" data-src="/voix/revision?v={{ bases }}&slow=1">écouter lentement</button>
 {% if group != 'HARD' %}<a href="/revision/{{ group }}">10 autres verbes</a>{% endif %}
 <a href="{{ '/difficiles' if group == 'HARD' else '/revision' }}">Retour</a>
</div>
{% endblock %}
"""

TEMPLATES["hard.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Verbes difficiles</h1>
{% if not user_name %}
 <p class="lede">Les verbes que tu rates ou passes en examen sont mémorisés ici pour que tu les retravailles. Il faut un compte pour les suivre.</p>
 <div class="row"><a class="btn" href="/connexion?next=/difficiles">Se connecter</a><a href="/inscription">Créer un compte</a></div>
{% elif not weak %}
 <p class="lede">Tu n'as aucun verbe difficile pour l'instant. Les verbes ratés ou passés en examen apparaîtront ici.</p>
 <a class="btn" href="/examen">Passer un examen</a>
{% else %}
 <p class="lede">Tu as <strong>{{ weak|length }}</strong> verbe(s) à retravailler. Un verbe quitte la liste après 2 bonnes réponses.</p>
 <div class="scroll"><table class="verbs">
  <thead><tr><th scope="col">Base</th><th scope="col">Prétérit</th><th scope="col">Participe passé</th><th scope="col">Français</th></tr></thead>
  <tbody>{% for v in weak %}<tr><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td class="fr">{{ v.fr }}</td></tr>{% endfor %}</tbody></table></div>
 <div class="row">
  <a class="btn" href="/revision/HARD">Réviser ces verbes</a>
  <form method="post" action="/examen/demarrer"><input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="HARD"><button class="linkbtn" type="submit">m'entraîner, sans points</button></form>
 </div>
{% endif %}
{% endblock %}
"""

TEMPLATES["exam_question.html"] = """{% extends "base.html" %}
{% block content %}
{% include "fb.html" %}
{% if error %}<div class="flash err" role="alert">{{ error }}</div>{% endif %}
<div class="qhead"><span>{{ 'Entraînement' if practice else 'Examen' }}</span><span>Question {{ number }}/{{ total }}</span></div>
<div class="progress" aria-hidden="true"><i data-percent="{{ percent }}"></i></div>
{% if mode == 'base' %}
 <div class="prompt">{{ word|upper }}</div>
 <p class="ask">Écris le prétérit, le participe passé et la traduction.</p>
{% else %}
 <div class="prompt">{{ word|upper }}</div>
 <p class="ask">Écris le verbe anglais, son prétérit et son participe passé.</p>
{% endif %}
<div class="row" style="margin-bottom:10px">
 <button class="speak" type="button" data-src="/voix/examen?q={{ index }}">écouter</button>
 <button class="speak" type="button" data-src="/voix/examen?q={{ index }}&slow=1">écouter lentement</button>
</div>
<form method="post" action="/examen/repondre" autocomplete="off" autocapitalize="none" spellcheck="false">
 <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="q" value="{{ index }}">
 <div class="answers">
  {% for label in labels %}<div class="field"><label for="a{{ loop.index }}">{{ label }}</label>
   <input id="a{{ loop.index }}" name="a{{ loop.index }}" type="text" maxlength="60" required{% if loop.first %} data-autofocus{% endif %} value="{{ values[loop.index0] }}"></div>{% endfor %}
 </div>
 <button class="btn" type="submit">Valider</button>
</form>
<div class="row" style="margin-top:22px">
 <form method="post" action="/examen/passer"><input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="q" value="{{ index }}"><button class="linkbtn" type="submit">Passer cette question</button></form>
 <form method="post" action="/examen/abandonner"><input type="hidden" name="csrf" value="{{ csrf() }}"><button class="linkbtn" type="submit">Abandonner</button></form>
</div>
{% endblock %}
"""

TEMPLATES["exam_result.html"] = """{% extends "base.html" %}
{% block content %}
{% include "fb.html" %}
{% if o.practice %}
 <h1>Entraînement terminé</h1>
 {% set mood = "happy" %}{% include "mascot.html" %}
 <p class="mark">{{ o.score }}/{{ o.total }}</p>
 <p>Verbes difficiles restants : <strong>{{ o.weak_left }}</strong></p>
 <p class="muted">Cet entraînement ne compte ni dans les points ni dans le classement.</p>
 <a class="btn" href="/difficiles">Continuer</a>
{% else %}
 <h1>Examen terminé</h1>
 {% set mood = "happy" if o.mark >= 10 else "sad" %}{% include "mascot.html" %}
 <p class="mark" data-count="{{ o.mark }}" data-suffix="/20"{% if o.mark >= 16 %} data-confetti{% endif %}>{{ o.mark }}/20</p>
 <p>Réponses justes : <strong>{{ o.score }}/{{ o.total }}</strong>. Points gagnés : <strong>{{ o.points }}</strong>.</p>
 <p>{% if o.new_record %}<strong>Nouveau record.</strong>{% else %}Ton record : <strong>{{ o.best }}/20</strong>.{% endif %}</p>
 <div class="row"><a class="btn" href="/examen">Nouvel examen</a><a href="/classement">Voir le classement</a></div>
{% endif %}
{% endblock %}
"""

TEMPLATES["login_required.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ heading }}</h1>
<p class="lede">{{ message }}</p>
<div class="row"><a class="btn" href="/connexion?next={{ next|urlencode }}">Se connecter</a><a href="/inscription">Créer un compte gratuit</a></div>
{% endblock %}
"""

TEMPLATES["stats.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Mes statistiques</h1>
<dl class="ledger">
 <div><dt>Meilleure note</dt><dd data-count="{{ s.best }}" data-suffix="/20">{{ s.best }}/20</dd></div>
 <div><dt>Dernière note</dt><dd>{{ s.last_score }}/20</dd></div>
 <div><dt>Examens passés</dt><dd>{{ s.exams }}</dd></div>
 <div><dt>Bonnes réponses</dt><dd>{{ s.correct }}/{{ s.total }}</dd></div>
 <div><dt>Précision</dt><dd data-count="{{ s.accuracy }}" data-suffix="%">{{ s.accuracy }}%</dd></div>
 <div><dt>Points au total</dt><dd data-count="{{ s.points }}">{{ s.points }}</dd></div>
 <div><dt>Points cette semaine</dt><dd data-count="{{ s.week_points }}">{{ s.week_points }}</dd></div>
 <div><dt>Verbes difficiles</dt><dd>{{ s.weak }}</dd></div>
</dl>
<h2>Cette semaine, jour par jour</h2>
<p>{{ days }}</p>
<p class="muted small">La semaine se remet à zéro le lundi à 00h UTC. Tes statistiques générales ne sont jamais remises à zéro.</p>
{% if can_link %}<div class="note"><p><strong>Tu as aussi des points dans le bot Telegram ?</strong> Fusionne-les avec ce compte.</p><a href="/lier">Lier mon compte Telegram</a></div>{% endif %}
{% endblock %}
"""

TEMPLATES["board.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Classement</h1>
<div class="tabs"><a href="/classement"{% if not weekly %} aria-current="page"{% endif %}>Général</a><a href="/classement/semaine"{% if weekly %} aria-current="page"{% endif %}>Cette semaine</a></div>
{% if weekly and winner %}<div class="note"><p>Vainqueur de la semaine dernière : <strong>{{ winner[0] }}</strong>, {{ winner[1] }} pts</p></div>{% endif %}
{% if rows %}
<table class="board">
 <tbody>{% for r in rows %}<tr><td class="rk">{{ loop.index }}</td>
  <td class="nm">{{ r.name }}{% if weekly %}<span class="days">{{ r.days_text }}</span>{% else %}<span class="days">record {{ r.best }}/20</span>{% endif %}</td>
  <td class="pt"><span data-count="{{ r.points }}" data-suffix=" pts">{{ r.points }} pts</span></td></tr>{% endfor %}</tbody>
</table>
{% else %}<p class="lede">{{ "Personne n'a encore marqué de points cette semaine." if weekly else 'Le classement est encore vide.' }} Termine un examen pour l'ouvrir.</p>{% endif %}
<p class="muted small">{% if weekly %}Nouvelle semaine dans {{ days_left }} jour{{ 's' if days_left > 1 }} (lundi, 00h UTC). {% endif %}10 points par bonne réponse. Les apprenants du bot Telegram et du site sont classés ensemble.</p>
{% endblock %}
"""

TEMPLATES["about.html"] = """{% extends "base.html" %}
{% block content %}
<h1>À propos</h1>
<p class="lede">{{ app_name }} t'aide à apprendre les {{ verb_count }} verbes irréguliers anglais, d'après le livre <em>E.L.L – Grammar</em>, pages 45 à 51.</p>
<p>Le site et le bot Telegram partagent la même base de données : un compte, les mêmes points, les mêmes classements et les mêmes verbes difficiles.</p>
{% if tg_link %}<p><a class="btn" href="{{ tg_link }}" rel="noopener">Ouvrir le bot Telegram</a></p>{% endif %}
<h2 style="margin-top:36px">Créateur</h2>
<p class="lede" style="margin-bottom:4px">{{ creator }}</p>
<p class="muted">Conçu, développé et mis en ligne par {{ creator }}. Version {{ version }}.</p>
<p class="muted small">© {{ year }} {{ creator }}. Tous droits réservés. Le code, le design et l'organisation de ce site et du bot Telegram ne peuvent être copiés ou réutilisés sans autorisation. Les verbes sont issus du livre <em>E.L.L – Grammar</em>, dont les droits appartiennent à ses auteurs.</p>
{% if contacts %}<p class="row" style="margin-top:6px">{% for label, url in contacts %}<a class="btn small ghost" href="{{ url }}" rel="noopener noreferrer" target="_blank">{{ label }}</a>{% endfor %}</p>{% endif %}
<h2 style="margin-top:36px">Confidentialité</h2>
<p>Le site ne garde que ton pseudo, ton mot de passe (chiffré, jamais lisible) et tes résultats. Ton pseudo apparaît publiquement dans les classements. Il n'y a ni e-mail, ni publicité, ni traceur.</p>
{% endblock %}
"""

TEMPLATES["help.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Aide</h1>
<h2>Sans compte</h2>
<p>Tu peux réviser, parcourir la liste des verbes et écouter la prononciation.</p>
<h2>Avec un compte gratuit</h2>
<p>Examens notés sur 20, verbes difficiles, statistiques et classements. Choisis un pseudo et un mot de passe d'au moins 8 caractères. Il n'y a pas d'e-mail : note bien ton mot de passe, il ne peut pas être récupéré.</p>
<h2>Répondre en examen</h2>
<p>Si le site affiche <strong>GO</strong>, écris <code>went</code>, <code>gone</code>, <code>aller</code> dans les trois cases.</p>
<p>Si le site affiche <strong>ALLER</strong>, écris <code>go</code>, <code>went</code>, <code>gone</code>.</p>
<p>Les accents et les majuscules ne comptent pas. Le bouton « écouter » lit uniquement le mot affiché, jamais la réponse.</p>
<h2>Points</h2>
<p>10 points par bonne réponse. Les verbes ratés ou passés deviennent « difficiles » et quittent la liste après 2 bonnes réponses.</p>
<p class="muted">Créé par {{ creator }}.</p>
{% endblock %}
"""

TEMPLATES["login.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Connexion</h1>
<form method="post" action="/connexion">
 <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="next" value="{{ next }}">
 <div class="field"><label for="u">Pseudo</label><input id="u" name="username" type="text" maxlength="24" autocomplete="username" required data-autofocus value="{{ username }}"></div>
 <div class="field"><label for="p">Mot de passe</label><input id="p" name="password" type="password" maxlength="128" autocomplete="current-password" required></div>
 <button class="btn" type="submit">Se connecter</button>
</form>
<p style="margin-top:22px"><a href="/mot-de-passe">Mot de passe oublié ?</a></p>
<p style="margin-top:22px">Pas encore de compte ? <a href="/inscription">Crée-en un</a>.</p>
{% endblock %}
"""

TEMPLATES["register.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Créer un compte</h1>
<form method="post" action="/inscription">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="hp" aria-hidden="true"><label for="w">Ne pas remplir</label><input id="w" name="website" type="text" tabindex="-1" autocomplete="off"></div>
 <div class="field"><label for="u">Pseudo, 3 à 24 caractères. Il apparaîtra dans les classements.</label><input id="u" name="username" type="text" minlength="3" maxlength="24" autocomplete="username" required data-autofocus value="{{ username }}"></div>
 <div class="field"><label for="p">Mot de passe, 8 caractères minimum</label><input id="p" name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <div class="field"><label for="p2">Confirmer le mot de passe</label><input id="p2" name="password2" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <button class="btn" type="submit">Créer mon compte</button>
 <p class="muted small" style="margin-top:14px">Sans e-mail, le mot de passe ne peut pas être récupéré : note-le bien.</p>
</form>
<p style="margin-top:22px">Déjà inscrit ? <a href="/connexion">Connecte-toi</a>.</p>
{% endblock %}
"""

TEMPLATES["link.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Lier mon compte Telegram</h1>
{% if linked %}
<p class="lede">Ton compte est déjà lié à Telegram : tes points sont les mêmes sur le site et dans le bot.</p>
<a class="btn" href="/stats">Mes statistiques</a>
{% else %}
<ol>
 <li>Dans le bot Telegram, tape <code>/lier</code> ou touche « Lier mon compte au site ».</li>
 <li>Le bot te donne un code de 8 caractères, valable 10 minutes.</li>
 <li>Saisis-le ci-dessous.</li>
</ol>
<form method="post" action="/lier" autocomplete="off" style="margin-top:22px">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="field"><label for="code">Code du bot</label><input id="code" name="code" type="text" maxlength="12" placeholder="ABCD-EFGH" required data-autofocus></div>
 <button class="btn" type="submit">Lier mes comptes</button>
</form>
<p class="muted small" style="margin-top:14px">Tes points, records et verbes difficiles sont additionnés. L'opération est définitive. Le pseudo Telegram est conservé pour le classement.</p>
{% if tg_link %}<a href="{{ tg_link }}" rel="noopener">Ouvrir le bot</a>{% endif %}
{% endif %}
{% endblock %}
"""

TEMPLATES["error.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ code }}</h1>
<p class="lede">{{ message }}</p>
<a class="btn" href="/">Retour à l'accueil</a>
{% endblock %}
"""

TEMPLATES["reset.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Mot de passe oublié</h1>
<p class="lede">Cette option marche si ton compte du site est lié à Telegram.</p>
<ol>
 <li>Dans le bot Telegram, tape <code>/motdepasse</code>.</li>
 <li>Le bot te donne un code valable 10 minutes.</li>
 <li>Saisis ton pseudo du site, ce code et ton nouveau mot de passe.</li>
</ol>
<form method="post" action="/mot-de-passe" autocomplete="off" style="margin-top:22px">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="field"><label for="u">Pseudo du site</label><input id="u" name="username" type="text" maxlength="24" required data-autofocus value="{{ username }}"></div>
 <div class="field"><label for="c">Code du bot</label><input id="c" name="code" type="text" maxlength="12" placeholder="ABCD-EFGH" required></div>
 <div class="field"><label for="p">Nouveau mot de passe, 8 caractères minimum</label><input id="p" name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <div class="field"><label for="p2">Confirmer le nouveau mot de passe</label><input id="p2" name="password2" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <button class="btn" type="submit">Changer mon mot de passe</button>
</form>
<p class="muted small" style="margin-top:18px">Ton compte n'est pas lié à Telegram ? Contacte l'administrateur ({{ creator }}), qui peut te donner un mot de passe temporaire.</p>
{% endblock %}
"""

TEMPLATES["account.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Mon compte</h1>
<h2>Changer mon mot de passe</h2>
<form method="post" action="/compte" autocomplete="off">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="field"><label for="cur">Mot de passe actuel</label><input id="cur" name="current" type="password" maxlength="128" autocomplete="current-password" required></div>
 <div class="field"><label for="p">Nouveau mot de passe, 8 caractères minimum</label><input id="p" name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <div class="field"><label for="p2">Confirmer le nouveau mot de passe</label><input id="p2" name="password2" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <button class="btn" type="submit">Enregistrer</button>
</form>
<p class="muted small" style="margin-top:14px">Les autres appareils connectés à ce compte seront déconnectés.</p>
{% endblock %}
"""
TEMPLATES["fb.html"] = """{% if fb %}<div class="fb {{ fb.kind }}">
{% if fb.kind != 'skip' %}{% set mood = 'happy' if fb.kind == 'good' else 'sad' %}{% include "mascot.html" %}{% endif %}
<b>{{ fb.text }}</b>{% if fb.expected %}<small>Réponse attendue : {{ fb.expected }}</small>{% endif %}</div>{% endif %}"""


TEMPLATES["mascot.html"] = """<svg class="mascot{% if mood %} is-{{ mood }}{% endif %}" viewBox="0 0 64 64" aria-hidden="true">
<circle cx="32" cy="5" r="3.5"/><path d="M32 9v4"/><circle cx="32" cy="36" r="23"/><circle cx="32" cy="36" r="19" stroke-width="1"/>
<path stroke-width="1.5" d="M32 19v3M32 50v3M15 36h3M46 36h3"/>
<path class="hand" d="M32 36V24"/><path class="hand" d="M32 36h9"/></svg>"""


TEMPLATES["games.html"] = """{% extends "base.html" %}
{% block content %}
<h1>Jouer en apprenant</h1>
<p class="lede">Choisis un jeu. Aucun compte nécessaire, et aucun point au classement.</p>
<noscript><div class="note"><p>Active JavaScript pour jouer.</p></div></noscript>
<div data-arena>
 <div hidden>{% for v in verbs %}<span data-v data-base="{{ v.base }}" data-fr="{{ v.fr }}" data-past="{{ fmt_past(v) }}" data-pp="{{ fmt_pp(v) }}" data-first="{{ v.past_all[0] }}" data-ok="{{ v.past_all|join('|') }}"></span>{% endfor %}</div>
 <div class="picks">
  <button class="pick" type="button" data-game-name="memoire" aria-pressed="false"><b>Mémoire</b><span>Retrouve les paires verbe et prétérit.</span></button>
  <button class="pick" type="button" data-game-name="vrai" aria-pressed="false"><b>Vrai ou faux</b><span>45 secondes contre la montre.</span></button>
  <button class="pick" type="button" data-game-name="lettres" aria-pressed="false"><b>Lettres mélangées</b><span>Reconstruis le prétérit, lettre par lettre.</span></button>
 </div>
 <section class="play" hidden>
  {% include "mascot.html" %}
  <div class="stage" aria-live="polite"></div>
 </section>
</div>
{% endblock %}
"""
