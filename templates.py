"""Gabarits Jinja du site. Les noms se terminent par .html : l'échappement automatique est actif."""

TEMPLATES: dict[str, str] = {}

TEMPLATES["base.html"] = """<!doctype html>
<html lang="{{ lang }}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{% if title %}{{ tr(title) }} – {% endif %}{{ app_name }}</title>
<meta name="description" content="{% if lang == 'en' %}The {{ verb_count }} English irregular verbs: practice, scored exams and leaderboards. Made by {{ creator }}.{% else %}Les {{ verb_count }} verbes irréguliers anglais : révision, examens notés sur 20, verbes à revoir et classements. Créé par {{ creator }}.{% endif %}">
<meta name="author" content="{{ creator }}">
<meta name="copyright" content="© {{ year }} {{ creator }}">
<meta name="theme-color" content="#fbf8f2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#101827" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="apple-touch-icon" href="/icon-180.png">
<link rel="stylesheet" href="/static/style.css?v={{ css_v }}">
</head>
<body>
<a class="skip" href="#contenu">{{ t('Aller au contenu', 'Skip to content') }}</a>
<header class="top">
 <div class="wrap">
  <a class="logo" href="/">{{ app_name }}</a>
  <div class="who">
   {% if user_name %}
    <a class="account" href="/compte" aria-label="{{ t('Mon compte', 'My account') }} : {{ user_name }}"><span class="avatar" aria-hidden="true">{{ user_name[0]|upper }}</span><span class="name">{{ user_name }}</span></a>
    <form method="post" action="/deconnexion"><input type="hidden" name="csrf" value="{{ csrf() }}"><button class="out" type="submit">{{ t('Quitter', 'Log out') }}</button></form>
   {% else %}
    <a class="signin" href="/connexion">{{ t('Se connecter', 'Log in') }}</a>
    <a class="signup" href="/inscription">{{ t("S'inscrire", 'Sign up') }}</a>
   {% endif %}
  </div>
  <a class="lang" href="/langue/{{ 'fr' if lang == 'en' else 'en' }}?next={{ path|urlencode }}" hreflang="{{ 'fr' if lang == 'en' else 'en' }}">{{ 'Français' if lang == 'en' else 'English' }}</a>
  <nav class="menu" aria-label="Navigation principale">
   {% for href, label in nav %}<a href="{{ href }}"{% if path == href or path.startswith(href + '/') %} aria-current="page"{% endif %}>{{ label }}</a>{% endfor %}
  </nav>
 </div>
</header>
<main class="wrap" id="contenu">
<div class="install" data-install hidden>
 <p><strong>{{ t('Installe', 'Install') }} {{ app_name }}</strong><br>{{ t('Ouvre le site en un toucher depuis une icône sur ton téléphone.', 'Open the site in one tap from an icon on your phone.') }}</p>
 <p data-install-help class="muted small" hidden></p>
 <div class="row"><button class="btn small" type="button" data-install-go hidden>{{ t('Installer', 'Install') }}</button></div>
</div>
{% for category, message in get_flashed_messages(with_categories=true) %}<div class="flash {{ category }}" role="status">{{ tr(message) }}</div>{% endfor %}
{% block content %}{% endblock %}
</main>
<footer>
 <div class="wrap">
  <p class="brand">{{ app_name }}</p>
  <nav class="tiles" aria-label="Liens du bas de page">
   <a class="f-about" href="/a-propos"{% if path == '/a-propos' %} aria-current="page"{% endif %}>{{ t('À propos', 'About') }}</a>
   <a class="f-help" href="/aide"{% if path == '/aide' %} aria-current="page"{% endif %}>{{ t('Aide', 'Help') }}</a>
   <button class="f-install" type="button" data-install-open hidden>{{ t('Installer', 'Install') }}</button>
   {% if tg_link %}<a class="f-bot" href="{{ tg_link }}" rel="noopener">{{ t('Bot Telegram', 'Telegram bot') }}</a>{% endif %}
   {% for label, url in contacts %}<a class="f-{{ label|lower }}" href="{{ url }}" rel="noopener noreferrer" target="_blank">{{ label }}</a>{% endfor %}
  </nav>
  <p class="legal">© {{ year }} <strong>{{ creator }}</strong>. {{ t('Tous droits réservés.', 'All rights reserved.') }}<br>Version {{ version }}</p>
 </div>
</footer>
<script src="/static/app.js?v={{ js_v }}" defer></script>
</body>
</html>
"""

TEMPLATES["home.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{% if lang == 'en' %}The {{ verb_count }} English irregular verbs: practise, write and listen.{% else %}Les {{ verb_count }} verbes irréguliers anglais, à réviser, écrire et écouter.{% endif %}</h1>
<section class="votd" aria-labelledby="votd-titre">
 <h2 class="votd-title" id="votd-titre"><span aria-hidden="true">★</span> {{ t('Verbe du jour', 'Verb of the day') }} <span aria-hidden="true">★</span></h2>
 <div class="forms">
  <div class="form"><span class="word">{{ votd.base }}</span><span class="label">base</span></div>
  <div class="form"><span class="word">{{ fmt_past(votd) }}</span><span class="label">{{ t('prétérit', 'past simple') }}</span></div>
  <div class="form"><span class="word">{{ fmt_pp(votd) }}</span><span class="label">{{ t('participe passé', 'past participle') }}</span></div>
 </div>
 <p class="fr">{{ votd.fr }}</p>
 <button class="speak" type="button" data-src="/voix/revision?v={{ votd.base }}">{{ t('Écouter', 'Listen') }}</button>
</section>
{% if lang == 'en' %}<p class="lede">The verbs from the book <em>E.L.L – Grammar</em>, pages 45 to 51. Same program and database as the Telegram bot: your points are the same everywhere.</p>{% else %}<p class="lede">Les verbes du livre <em>E.L.L – Grammar</em>, pages 45 à 51. Le même programme que le bot Telegram, avec la même base de données : tes points sont les mêmes partout.</p>{% endif %}


<div class="row">
 <a class="btn" href="/revision">{{ t('Commencer à réviser', 'Start practising') }}</a>
 {% if user_name %}<a href="/examen">{{ t('Passer un examen', 'Take an exam') }}</a>{% else %}<a href="/inscription">{{ t('Créer un compte gratuit', 'Create a free account') }}</a>{% endif %}
</div>

<nav class="index" aria-label="{{ t('Rubriques', 'Sections') }}">
 <a class="item" href="/revision"><span class="t">{{ t('Révision', 'Practice') }}</span><span class="d">{{ t('Des fiches de 10 verbes par groupe, avec la prononciation. Sans compte.', 'Sets of 10 verbs per group, with audio. No account needed.') }}</span></a>
 <a class="item" href="/verbes"><span class="t">{{ t('Tous les verbes', 'All verbs') }}</span><span class="d">{{ t('La liste complète, avec recherche et audio.', 'The full list, with search and audio.') }}</span></a>
 <a class="item" href="/examen"><span class="t">{{ t('Examen', 'Exam') }}</span><span class="d">{{ t('10 questions, une note sur 20, 10 points par bonne réponse.', '10 questions, a score out of 20, 10 points per correct answer.') }}</span></a>
 <a class="item" href="/difficiles"><span class="t">{{ t('Verbes à revoir', 'Verbs to review') }}</span><span class="d">{{ t("Tes erreurs reviennent ici jusqu'à ce que tu les maîtrises.", 'Your mistakes come back here until you master them.') }}</span></a>
 <a class="item" href="/classement"><span class="t">{{ t('Classement', 'Leaderboard') }}</span><span class="d">{{ t('Général et de la semaine, avec le vainqueur de la semaine dernière.', "Overall and weekly, with last week's winner.") }}</span></a>
 <a class="item" href="/stats"><span class="t">{{ t('Mes statistiques', 'My statistics') }}</span><span class="d">{{ t('Précision, record et points.', 'Accuracy, best score and points.') }}</span></a>
</nav>

{% if tg_link %}{% if lang == 'en' %}<div class="note"><p><strong>Also on Telegram.</strong> The same program in the bot, with the same points.</p><a href="{{ tg_link }}" rel="noopener">Open the bot</a></div>{% else %}<div class="note"><p><strong>Aussi sur Telegram.</strong> Le même programme dans le bot, avec les mêmes points.</p><a href="{{ tg_link }}" rel="noopener">Ouvrir le bot</a></div>{% endif %}{% endif %}
{% if can_link %}{% if lang == 'en' %}<div class="note"><p><strong>Already using the bot?</strong> Link your account to merge your Telegram and website points.</p><a href="/lier">Link my account</a></div>{% else %}<div class="note"><p><strong>Tu utilises déjà le bot ?</strong> Lie ton compte pour fusionner tes points Telegram et ceux du site.</p><a href="/lier">Lier mon compte</a></div>{% endif %}{% endif %}
{% if lang == 'en' %}<p class="muted">{{ learners }} learner{{ 's' if learners > 1 }} training here and on Telegram.</p>{% else %}<p class="muted">{{ learners }} apprenant{{ 's' if learners > 1 }} s'entraîne{{ 'nt' if learners > 1 }} ici et sur Telegram.</p>{% endif %}
<p class="signature">{{ t('Conçu et développé par', 'Designed and built by') }} {{ creator }}.</p>
{% endblock %}
"""

TEMPLATES["verbs.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ t('Tous les verbes', 'All verbs') }}</h1>
<form method="get" action="/verbes">
 <div class="cols">
  <div class="field"><label for="q">{{ t('Rechercher', 'Search') }}</label><input id="q" type="search" name="q" value="{{ q }}" maxlength="40" placeholder="go, aller, went"></div>
  <div class="field"><label for="g">{{ t('Groupe', 'Group') }}</label>
   <select id="g" name="g"><option value="">{{ t('Tous', 'All') }}</option>{% for key, name in groups %}<option value="{{ key }}"{% if g == key %} selected{% endif %}>{{ tr(name) }}</option>{% endfor %}</select></div>
 </div>
 <button class="btn small" type="submit">{{ t('Filtrer', 'Filter') }}</button>
</form>
<p class="muted" style="margin-top:18px">{{ verbs|length }} {{ t('verbe(s)', 'verb(s)') }}</p>
<div class="scroll">
<table class="verbs">
 <thead><tr><th scope="col">Base</th><th scope="col">{{ t('Prétérit', 'Past simple') }}</th><th scope="col">{{ t('Participe passé', 'Past participle') }}</th><th scope="col">{{ t('Français', 'French') }}</th><th scope="col"><span class="skip">Audio</span></th></tr></thead>
 <tbody>
 {% for v in verbs %}<tr><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td class="fr">{{ v.fr }}</td>
  <td class="right"><button class="speak" type="button" aria-label="{{ t('Écouter', 'Listen to') }} {{ v.base }}" data-src="/voix/revision?v={{ v.base }}">{{ t('Écouter', 'Listen') }}</button></td></tr>
 {% else %}<tr><td colspan="5" class="muted">{{ t('Aucun verbe ne correspond.', 'No matching verb.') }}</td></tr>{% endfor %}
 </tbody>
</table>
</div>
{% endblock %}
"""

TEMPLATES["groups.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ tr(heading) }}</h1>
<p class="lede">{{ tr(intro) }}</p>
<div class="index">
{% for key, name in groups %}
 {% if action_post %}
 <form method="post" action="{{ action }}" class="item" style="display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 0;border-top:1px solid var(--rule)">
  <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="{{ key }}">
  <span><span class="t" style="display:block;font-family:var(--serif);font-size:1.25rem;font-weight:600">{{ tr(name) }}</span><span class="d muted">{{ counts[key] }} {{ t('verbes', 'verbs') }}</span></span>
  <button class="btn small" type="submit">{{ tr(cta) }}</button></form>
 {% else %}
 <a class="item" href="{{ action }}/{{ key }}"><span class="t">{{ tr(name) }}</span><span class="d">{{ counts[key] }} {{ t('verbes', 'verbs') }}</span></a>
 {% endif %}
{% endfor %}
 {% if action_post %}
 <form method="post" action="{{ action }}" class="item" style="display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)">
  <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="ALL">
  <span><span class="t">{{ t('Tous les verbes', 'All verbs') }}</span><span class="d muted">{{ total }} {{ t('verbes', 'verbs') }}</span></span>
  <button class="btn small" type="submit">{{ tr(cta) }}</button></form>
 {% else %}
 <a class="item" href="{{ action }}/ALL"><span class="t">{{ t('Tous les verbes', 'All verbs') }}</span><span class="d">{{ total }} {{ t('verbes', 'verbs') }}</span></a>
 {% endif %}
</div>
{% endblock %}
"""

TEMPLATES["revision.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ tr(group_name) }}</h1>
{% if not user_name and group != 'HARD' %}{% if lang == 'en' %}<div class="note"><p>Without an account, sets are picked at random. <a href="/inscription">Create an account</a> so that no verb repeats until you have seen the whole group.</p></div>{% else %}<div class="note"><p>Sans compte, les fiches sont tirées au hasard. <a href="/inscription">Crée un compte</a> pour ne jamais revoir les mêmes verbes avant d'avoir fait le tour du groupe.</p></div>{% endif %}{% endif %}
<button class="btn" type="button" data-play hidden>{{ t('Tester ma compréhension sur ces verbes', 'Test me on these verbs') }}</button>
<section class="game" data-game hidden aria-live="polite">
 <div class="progress" aria-hidden="true"><i></i></div>
 {% include "mascot.html" %}
 <div class="one"><p class="word"></p>
</div>
 <p class="q"></p>
 <div class="choices"></div>
 <p class="msg"></p>
 <button class="speak" type="button" data-one hidden>{{ t('Écouter ce verbe', 'Listen to this verb') }}</button>
 <button class="btn" type="button" data-next hidden>{{ t('Continuer', 'Continue') }}</button>
 <button class="btn ghost" type="button" data-retry hidden>{{ t('Revoir mes erreurs', 'Retry my mistakes') }}</button>
</section>
<div class="scroll" data-list>
<table class="verbs">
 <thead><tr><th scope="col">Base</th><th scope="col">{{ t('Prétérit', 'Past simple') }}</th><th scope="col">{{ t('Participe passé', 'Past participle') }}</th><th scope="col">{{ t('Français', 'French') }}</th><th scope="col"><span class="skip">Audio</span></th></tr></thead>
 <tbody>{% for v in batch %}<tr data-base="{{ v.base }}" data-fr="{{ v.fr }}" data-past="{{ fmt_past(v) }}" data-pp="{{ fmt_pp(v) }}"><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td class="fr">{{ v.fr }}</td><td class="right"><button class="speak" type="button" aria-label="{{ t('Écouter', 'Listen to') }} {{ v.base }}" data-src="/voix/revision?v={{ v.base }}">{{ t('Écouter', 'Listen') }}</button></td></tr>{% endfor %}</tbody>
</table>
</div>
<div class="listen">
 <button class="speak" type="button" data-src="/voix/revision?v={{ bases }}">{{ t('Écouter les verbes', 'Listen to the verbs') }}</button>
 <button class="speak" type="button" data-src="/voix/revision?v={{ bases }}&slow=1">{{ t('Lentement', 'Slowly') }}</button>
</div>
<div class="row">
 {% if group != 'HARD' %}<a href="/revision/{{ group }}">{{ t('10 autres verbes', '10 more verbs') }}</a>{% endif %}
 <a href="{{ '/difficiles' if group == 'HARD' else '/revision' }}">{{ t('Retour', 'Back') }}</a>
</div>
{% endblock %}
"""

TEMPLATES["hard.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ t('Verbes à revoir', 'Verbs to review') }}</h1>
{% if not user_name %}
 {% if lang == 'en' %}<p class="lede">Verbs you miss or skip in exams are saved here so you can work on them. You need an account to track them.</p>{% else %}<p class="lede">Les verbes que tu rates ou passes en examen sont mémorisés ici pour que tu les retravailles. Il faut un compte pour les suivre.</p>{% endif %}
 <div class="row"><a class="btn" href="/connexion?next=/difficiles">{{ t('Se connecter', 'Log in') }}</a><a href="/inscription">{{ t('Créer un compte', 'Create an account') }}</a></div>
{% elif not weak %}
 {% if lang == 'en' %}<p class="lede">No verbs to review yet. Verbs you miss or skip in exams will show up here.</p>{% else %}<p class="lede">Tu n'as aucun verbe à revoir pour l'instant. Les verbes ratés ou passés en examen apparaîtront ici.</p>{% endif %}
 <a class="btn" href="/examen">{{ t('Passer un examen', 'Take an exam') }}</a>
{% else %}
 {% if lang == 'en' %}<p class="lede">You have <strong>{{ weak|length }}</strong> verb(s) to work on. A verb leaves the list after 2 correct answers.</p>{% else %}<p class="lede">Tu as <strong>{{ weak|length }}</strong> verbe(s) à retravailler. Un verbe quitte la liste après 2 bonnes réponses.</p>{% endif %}
 <div class="scroll"><table class="verbs">
  <thead><tr><th scope="col">Base</th><th scope="col">{{ t('Prétérit', 'Past simple') }}</th><th scope="col">{{ t('Participe passé', 'Past participle') }}</th><th scope="col">{{ t('Français', 'French') }}</th></tr></thead>
  <tbody>{% for v in weak %}<tr><td class="b">{{ v.base }}</td><td>{{ fmt_past(v) }}</td><td>{{ fmt_pp(v) }}</td><td class="fr">{{ v.fr }}</td></tr>{% endfor %}</tbody></table></div>
 <div class="row">
  <a class="btn" href="/revision/HARD">{{ t('Réviser ces verbes', 'Study these verbs') }}</a>
  <form method="post" action="/examen/demarrer"><input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="group" value="HARD"><button class="linkbtn" type="submit">{{ t("m'entraîner, sans points", 'practise without points') }}</button></form>
 </div>
{% endif %}
{% endblock %}
"""

TEMPLATES["exam_question.html"] = """{% extends "base.html" %}
{% block content %}
{% include "fb.html" %}
{% if error %}<div class="flash err" role="alert">{{ tr(error) }}</div>{% endif %}
<div class="qhead"><span>{{ t('Entraînement', 'Practice') if practice else t('Examen', 'Exam') }}</span><span>{{ t('Question', 'Question') }} {{ number }}/{{ total }}</span></div>
<div class="progress" aria-hidden="true"><i data-percent="{{ percent }}"></i></div>
<p class="ask"><strong>{{ tr(given) }}</strong></p>
<div class="prompt">{{ word|upper }}</div>
<p class="ask">{{ t('Trouve les trois autres formes.', 'Find the other three forms.') }}</p>
<div class="row" style="margin-bottom:10px">
 <button class="speak" type="button" data-src="/voix/examen?q={{ index }}">{{ t('Écouter', 'Listen') }}</button>
 <button class="speak" type="button" data-src="/voix/examen?q={{ index }}&slow=1">{{ t('Lentement', 'Slowly') }}</button>
</div>
<form method="post" action="/examen/repondre" autocomplete="off" autocapitalize="none" spellcheck="false">
 <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="q" value="{{ index }}">
 <div class="answers">
  {% for label in labels %}<div class="field"><label for="a{{ loop.index }}">{{ tr(label) }}</label>
   <input id="a{{ loop.index }}" name="a{{ loop.index }}" type="text" maxlength="60" required{% if loop.first %} data-autofocus{% endif %} value="{{ values[loop.index0] }}"></div>{% endfor %}
 </div>
 <button class="btn" type="submit">{{ t('Valider', 'Check') }}</button>
</form>
<div class="row" style="margin-top:22px">
 <form method="post" action="/examen/passer"><input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="q" value="{{ index }}"><button class="linkbtn" type="submit">{{ t('Passer cette question', 'Skip this question') }}</button></form>
 <form method="post" action="/examen/abandonner"><input type="hidden" name="csrf" value="{{ csrf() }}"><button class="linkbtn" type="submit">{{ t('Abandonner', 'Quit') }}</button></form>
</div>
{% endblock %}
"""

TEMPLATES["exam_result.html"] = """{% extends "base.html" %}
{% block content %}
{% include "fb.html" %}
{% if o.practice %}
 <h1>{{ t('Entraînement terminé', 'Practice finished') }}</h1>
 {% set mood = "happy" %}{% include "mascot.html" %}
 <p class="mark">{{ o.score }}/{{ o.total }}</p>
 <p>{{ t('Verbes à revoir restants :', 'Verbs left to review:') }} <strong>{{ o.weak_left }}</strong></p>
 <p class="muted">{{ t('Cet entraînement ne compte ni dans les points ni dans le classement.', 'This practice does not count towards points or the leaderboard.') }}</p>
 <a class="btn" href="/difficiles">{{ t('Continuer', 'Continue') }}</a>
{% else %}
 <h1>{{ t('Examen terminé', 'Exam finished') }}</h1>
 {% set mood = "happy" if o.mark >= 10 else "sad" %}{% include "mascot.html" %}
 <p class="mark" data-count="{{ o.mark }}" data-suffix="/20"{% if o.mark >= 16 %} data-confetti{% endif %}>{{ o.mark }}/20</p>
 <p>{{ t('Réponses justes :', 'Correct answers:') }} <strong>{{ o.score }}/{{ o.total }}</strong>. {{ t('Points gagnés :', 'Points earned:') }} <strong>{{ o.points }}</strong>.</p>
 <p>{% if o.new_record %}<strong>{{ t('Nouveau record.', 'New record.') }}</strong>{% else %}{{ t('Ton record :', 'Your best:') }} <strong>{{ o.best }}/20</strong>.{% endif %}</p>
 <div class="row"><a class="btn" href="/examen">{{ t('Nouvel examen', 'New exam') }}</a><a href="/classement">{{ t('Voir le classement', 'See the leaderboard') }}</a></div>
{% endif %}
{% endblock %}
"""

TEMPLATES["login_required.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ tr(heading) }}</h1>
<p class="lede">{{ tr(message) }}</p>
<div class="row"><a class="btn" href="/connexion?next={{ next|urlencode }}">{{ t('Se connecter', 'Log in') }}</a><a href="/inscription">{{ t('Créer un compte gratuit', 'Create a free account') }}</a></div>
{% endblock %}
"""

TEMPLATES["stats.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ t('Mes statistiques', 'My statistics') }}</h1>
<dl class="ledger">
 <div><dt>{{ t('Meilleure note', 'Best score') }}</dt><dd data-count="{{ s.best }}" data-suffix="/20">{{ s.best }}/20</dd></div>
 <div><dt>{{ t('Dernière note', 'Last score') }}</dt><dd>{{ s.last_score }}/20</dd></div>
 <div><dt>{{ t('Examens passés', 'Exams taken') }}</dt><dd>{{ s.exams }}</dd></div>
 <div><dt>{{ t('Bonnes réponses', 'Correct answers') }}</dt><dd>{{ s.correct }}/{{ s.total }}</dd></div>
 <div><dt>{{ t('Précision', 'Accuracy') }}</dt><dd data-count="{{ s.accuracy }}" data-suffix="%">{{ s.accuracy }}%</dd></div>
 <div><dt>{{ t('Points au total', 'Total points') }}</dt><dd data-count="{{ s.points }}">{{ s.points }}</dd></div>
 <div><dt>{{ t('Points cette semaine', 'Points this week') }}</dt><dd data-count="{{ s.week_points }}">{{ s.week_points }}</dd></div>
 <div><dt>{{ t('Verbes à revoir', 'Verbs to review') }}</dt><dd>{{ s.weak }}</dd></div>
</dl>
<h2>{{ t('Cette semaine, jour par jour', 'This week, day by day') }}</h2>
<p>{{ tr_days(days) }}</p>
{% if lang == 'en' %}<p class="muted small">The week resets on Monday at 00:00 UTC. Your overall statistics are never reset.</p>{% else %}<p class="muted small">La semaine se remet à zéro le lundi à 00h UTC. Tes statistiques générales ne sont jamais remises à zéro.</p>{% endif %}
{% if can_link %}{% if lang == 'en' %}<div class="note"><p><strong>Do you also have points in the Telegram bot?</strong> Merge them with this account.</p><a href="/lier">Link my Telegram account</a></div>{% else %}<div class="note"><p><strong>Tu as aussi des points dans le bot Telegram ?</strong> Fusionne-les avec ce compte.</p><a href="/lier">Lier mon compte Telegram</a></div>{% endif %}{% endif %}
{% endblock %}
"""

TEMPLATES["board.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ t('Classement', 'Leaderboard') }}</h1>
<div class="tabs"><a href="/classement"{% if not weekly %} aria-current="page"{% endif %}>{{ t('Général', 'Overall') }}</a><a href="/classement/semaine"{% if weekly %} aria-current="page"{% endif %}>{{ t('Cette semaine', 'This week') }}</a></div>
{% if weekly and winner %}<div class="note"><p>{{ t('Vainqueur de la semaine dernière :', "Last week's winner:") }} <strong>{{ winner[0] }}</strong>, {{ winner[1] }} pts</p></div>{% endif %}
{% if rows %}
<table class="board">
 <tbody>{% for r in rows %}<tr><td class="rk">{{ loop.index }}</td>
  <td class="nm">{{ r.name }}{% if weekly %}<span class="days">{{ tr_days(r.days_text) }}</span>{% else %}<span class="days">{{ t('record', 'best') }} {{ r.best }}/20</span>{% endif %}</td>
  <td class="pt"><span data-count="{{ r.points }}" data-suffix=" pts">{{ r.points }} pts</span></td></tr>{% endfor %}</tbody>
</table>
{% else %}<p class="lede">{{ t("Personne n'a encore marqué de points cette semaine.", 'Nobody has scored yet this week.') if weekly else t('Le classement est encore vide.', 'The leaderboard is still empty.') }} {{ t("Termine un examen pour l'ouvrir.", 'Finish an exam to open it.') }}</p>{% endif %}
{% if lang == 'en' %}<p class="muted small">{% if weekly %}New week in {{ days_left }} day{{ 's' if days_left > 1 }} (Monday, 00:00 UTC). {% endif %}10 points per correct answer. Telegram bot and website learners are ranked together.</p>{% else %}<p class="muted small">{% if weekly %}Nouvelle semaine dans {{ days_left }} jour{{ 's' if days_left > 1 }} (lundi, 00h UTC). {% endif %}10 points par bonne réponse. Les apprenants du bot Telegram et du site sont classés ensemble.</p>{% endif %}
{% endblock %}
"""

TEMPLATES["about.html"] = """{% extends "base.html" %}
{% block content %}
{% if lang == 'en' %}
<h1>About</h1>
<p class="lede">{{ app_name }} helps you learn the {{ verb_count }} English irregular verbs, from the book <em>E.L.L – Grammar</em>, pages 45 to 51.</p>
<p>The website and the Telegram bot share one database: one account, the same points, leaderboards and verbs to review.</p>
{% if tg_link %}<p><a class="btn" href="{{ tg_link }}" rel="noopener">Open the Telegram bot</a></p>{% endif %}
<h2 style="margin-top:36px">Creator</h2>
<p class="lede" style="margin-bottom:4px">{{ creator }}</p>
<p class="muted">Designed, built and published by {{ creator }}. Version {{ version }}.</p>
<p class="muted small">© {{ year }} {{ creator }}. All rights reserved. The code, design and structure of this website and Telegram bot may not be copied or reused without permission. The verbs come from the book <em>E.L.L – Grammar</em>, whose rights belong to its authors.</p>
{% if contacts %}<p class="row" style="margin-top:6px">{% for label, url in contacts %}<a class="btn small ghost" href="{{ url }}" rel="noopener noreferrer" target="_blank">{{ label }}</a>{% endfor %}</p>{% endif %}
<h2 style="margin-top:36px">Privacy</h2>
<p>The site only keeps your username, your password (hashed, never readable) and your results. Your username is shown publicly on the leaderboards. No e-mail, no ads, no trackers.</p>
{% else %}
<h1>À propos</h1>
<p class="lede">{{ app_name }} t'aide à apprendre les {{ verb_count }} verbes irréguliers anglais, d'après le livre <em>E.L.L – Grammar</em>, pages 45 à 51.</p>
<p>Le site et le bot Telegram partagent la même base de données : un compte, les mêmes points, les mêmes classements et les mêmes verbes à revoir.</p>
{% if tg_link %}<p><a class="btn" href="{{ tg_link }}" rel="noopener">Ouvrir le bot Telegram</a></p>{% endif %}
<h2 style="margin-top:36px">Créateur</h2>
<p class="lede" style="margin-bottom:4px">{{ creator }}</p>
<p class="muted">Conçu, développé et mis en ligne par {{ creator }}. Version {{ version }}.</p>
<p class="muted small">© {{ year }} {{ creator }}. Tous droits réservés. Le code, le design et l'organisation de ce site et du bot Telegram ne peuvent être copiés ou réutilisés sans autorisation. Les verbes sont issus du livre <em>E.L.L – Grammar</em>, dont les droits appartiennent à ses auteurs.</p>
{% if contacts %}<p class="row" style="margin-top:6px">{% for label, url in contacts %}<a class="btn small ghost" href="{{ url }}" rel="noopener noreferrer" target="_blank">{{ label }}</a>{% endfor %}</p>{% endif %}
<h2 style="margin-top:36px">Confidentialité</h2>
<p>Le site ne garde que ton pseudo, ton mot de passe (chiffré, jamais lisible) et tes résultats. Ton pseudo apparaît publiquement dans les classements. Il n'y a ni e-mail, ni publicité, ni traceur.</p>
{% endif %}
{% endblock %}
"""

TEMPLATES["help.html"] = """{% extends "base.html" %}
{% block content %}
{% if lang == 'en' %}
<h1>Help</h1>
<h2>Without an account</h2>
<p>You can practise, browse the verb list and listen to the pronunciation.</p>
<h2>With a free account</h2>
<p>Exams scored out of 20, verbs to review, statistics and leaderboards. Choose a username and a password of at least 8 characters. There is no e-mail: write your password down, it cannot be recovered.</p>
<h2>Answering in an exam</h2>
<p>The site gives one random form (base, past simple, past participle or French translation) and you write the other three. For example, if it shows the past simple <strong>WENT</strong>, write <code>go</code>, <code>gone</code>, <code>aller</code>.</p>
<p>Capital letters do not matter. The "Listen" button only reads the word shown, never the answer.</p>
<h2>Points</h2>
<p>10 points per correct answer. Missed or skipped verbs go to "To review" and leave the list after 2 correct answers.</p>
<p class="muted">Made by {{ creator }}.</p>
{% else %}
<h1>Aide</h1>
<h2>Sans compte</h2>
<p>Tu peux réviser, parcourir la liste des verbes et écouter la prononciation.</p>
<h2>Avec un compte gratuit</h2>
<p>Examens notés sur 20, verbes à revoir, statistiques et classements. Choisis un pseudo et un mot de passe d'au moins 8 caractères. Il n'y a pas d'e-mail : note bien ton mot de passe, il ne peut pas être récupéré.</p>
<h2>Répondre en examen</h2>
<p>Le site donne une forme au hasard (base, prétérit, participe passé ou traduction française) et tu écris les trois autres. Exemple : s'il affiche le prétérit <strong>WENT</strong>, écris <code>go</code>, <code>gone</code>, <code>aller</code>.</p>
<p>Les accents et les majuscules ne comptent pas. Le bouton « écouter » lit uniquement le mot affiché, jamais la réponse.</p>
<h2>Points</h2>
<p>10 points par bonne réponse. Les verbes ratés ou passés passent dans « À revoir » et quittent la liste après 2 bonnes réponses.</p>
<p class="muted">Créé par {{ creator }}.</p>
{% endif %}
{% endblock %}
"""

TEMPLATES["login.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ t('Connexion', 'Log in') }}</h1>
<form method="post" action="/connexion">
 <input type="hidden" name="csrf" value="{{ csrf() }}"><input type="hidden" name="next" value="{{ next }}">
 <div class="field"><label for="u">{{ t('Pseudo', 'Username') }}</label><input id="u" name="username" type="text" maxlength="24" autocomplete="username" required data-autofocus value="{{ username }}"></div>
 <div class="field"><label for="p">{{ t('Mot de passe', 'Password') }}</label><input id="p" name="password" type="password" maxlength="128" autocomplete="current-password" required></div>
 <button class="btn" type="submit">{{ t('Se connecter', 'Log in') }}</button>
</form>
<p style="margin-top:22px"><a href="/mot-de-passe">{{ t('Mot de passe oublié ?', 'Forgot your password?') }}</a></p>
<p style="margin-top:22px">{{ t('Pas encore de compte ?', 'No account yet?') }} <a href="/inscription">{{ t('Crée-en un', 'Create one') }}</a>.</p>
{% endblock %}
"""

TEMPLATES["register.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ t('Créer un compte', 'Create an account') }}</h1>
<form method="post" action="/inscription">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="hp" aria-hidden="true"><label for="w">{{ t('Ne pas remplir', 'Leave empty') }}</label><input id="w" name="website" type="text" tabindex="-1" autocomplete="off"></div>
 <div class="field"><label for="u">{{ t('Pseudo, 3 à 24 caractères. Il apparaîtra dans les classements.', 'Username, 3 to 24 characters. It will appear on the leaderboards.') }}</label><input id="u" name="username" type="text" minlength="3" maxlength="24" autocomplete="username" required data-autofocus value="{{ username }}"></div>
 <div class="field"><label for="p">{{ t('Mot de passe, 8 caractères minimum', 'Password, at least 8 characters') }}</label><input id="p" name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <div class="field"><label for="p2">{{ t('Confirmer le mot de passe', 'Confirm password') }}</label><input id="p2" name="password2" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <button class="btn" type="submit">{{ t('Créer mon compte', 'Create my account') }}</button>
 <p class="muted small" style="margin-top:14px">{{ t('Sans e-mail, le mot de passe ne peut pas être récupéré : note-le bien.', 'There is no e-mail, so the password cannot be recovered: write it down.') }}</p>
</form>
<p style="margin-top:22px">{{ t('Déjà inscrit ?', 'Already registered?') }} <a href="/connexion">{{ t('Connecte-toi', 'Log in') }}</a>.</p>
{% endblock %}
"""

TEMPLATES["link.html"] = """{% extends "base.html" %}
{% block content %}
{% if lang == 'en' %}
<h1>Link my Telegram account</h1>
{% if linked %}
<p class="lede">Your account is already linked to Telegram: your points are the same on the website and in the bot.</p>
<a class="btn" href="/stats">My statistics</a>
{% else %}
<ol>
 <li>In the Telegram bot, type <code>/lier</code>.</li>
 <li>The bot gives you an 8-character code, valid for 10 minutes.</li>
 <li>Enter it below.</li>
</ol>
<form method="post" action="/lier" autocomplete="off" style="margin-top:22px">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="field"><label for="code">Bot code</label><input id="code" name="code" type="text" maxlength="12" placeholder="ABCD-EFGH" required data-autofocus></div>
 <button class="btn" type="submit">Link my accounts</button>
</form>
<p class="muted small" style="margin-top:14px">Your points, records and verbs to review are added together. This cannot be undone. The Telegram username is kept for the leaderboard.</p>
{% if tg_link %}<a href="{{ tg_link }}" rel="noopener">Open the bot</a>{% endif %}
{% endif %}
{% else %}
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
<p class="muted small" style="margin-top:14px">Tes points, records et verbes à revoir sont additionnés. L'opération est définitive. Le pseudo Telegram est conservé pour le classement.</p>
{% if tg_link %}<a href="{{ tg_link }}" rel="noopener">Ouvrir le bot</a>{% endif %}
{% endif %}
{% endif %}
{% endblock %}
"""

TEMPLATES["error.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ code }}</h1>
<p class="lede">{{ message }}</p>
<a class="btn" href="/">{{ t("Retour à l'accueil", 'Back to home') }}</a>
{% endblock %}
"""

TEMPLATES["reset.html"] = """{% extends "base.html" %}
{% block content %}
{% if lang == 'en' %}
<h1>Forgot your password</h1>
<p class="lede">This works if your website account is linked to Telegram.</p>
<ol>
 <li>In the Telegram bot, type <code>/motdepasse</code>.</li>
 <li>The bot gives you a code valid for 10 minutes.</li>
 <li>Enter your website username, this code and your new password.</li>
</ol>
<form method="post" action="/mot-de-passe" autocomplete="off" style="margin-top:22px">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="field"><label for="u">Website username</label><input id="u" name="username" type="text" maxlength="24" required data-autofocus value="{{ username }}"></div>
 <div class="field"><label for="c">Bot code</label><input id="c" name="code" type="text" maxlength="12" placeholder="ABCD-EFGH" required></div>
 <div class="field"><label for="p">New password, at least 8 characters</label><input id="p" name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <div class="field"><label for="p2">Confirm new password</label><input id="p2" name="password2" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <button class="btn" type="submit">Change my password</button>
</form>
<p class="muted small" style="margin-top:18px">Account not linked to Telegram? Contact the administrator ({{ creator }}), who can give you a temporary password.</p>
{% else %}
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
{% endif %}
{% endblock %}
"""

TEMPLATES["account.html"] = """{% extends "base.html" %}
{% block content %}
<h1>{{ t('Mon compte', 'My account') }}</h1>
<h2>{{ t('Changer mon pseudo', 'Change my username') }}</h2>
<form method="post" action="/compte/pseudo" autocomplete="off">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="field"><label for="nu">{{ t('Nouveau pseudo, 3 à 24 caractères', 'New username, 3 to 24 characters') }}</label><input id="nu" name="username" type="text" minlength="3" maxlength="24" required value="{{ user_name }}"></div>
 <div class="field"><label for="nc">{{ t('Mot de passe actuel', 'Current password') }}</label><input id="nc" name="current" type="password" maxlength="128" autocomplete="current-password" required></div>
 <button class="btn" type="submit">{{ t('Changer mon pseudo', 'Change my username') }}</button>
</form>
<h2>{{ t('Changer mon mot de passe', 'Change my password') }}</h2>
<form method="post" action="/compte" autocomplete="off">
 <input type="hidden" name="csrf" value="{{ csrf() }}">
 <div class="field"><label for="cur">{{ t('Mot de passe actuel', 'Current password') }}</label><input id="cur" name="current" type="password" maxlength="128" autocomplete="current-password" required></div>
 <div class="field"><label for="p">{{ t('Nouveau mot de passe, 8 caractères minimum', 'New password, at least 8 characters') }}</label><input id="p" name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <div class="field"><label for="p2">{{ t('Confirmer le nouveau mot de passe', 'Confirm new password') }}</label><input id="p2" name="password2" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></div>
 <button class="btn" type="submit">{{ t('Enregistrer', 'Save') }}</button>
</form>
<p class="muted small" style="margin-top:14px">{{ t('Les autres appareils connectés à ce compte seront déconnectés.', 'Other devices signed in to this account will be logged out.') }}</p>
{% endblock %}
"""
TEMPLATES["fb.html"] = """{% if fb %}<div class="fb {{ fb.kind }}">
{% if fb.kind != 'skip' %}{% set mood = 'happy' if fb.kind == 'good' else 'sad' %}{% include "mascot.html" %}{% endif %}
<b>{{ tr(fb.text) }}</b>{% if fb.expected %}<small>{{ t('Réponse attendue :', 'Expected answer:') }} {{ fb.expected }}</small>{% endif %}</div>{% endif %}"""


TEMPLATES["mascot.html"] = """<svg class="mascot{% if mood %} is-{{ mood }}{% endif %}" viewBox="0 0 64 64" aria-hidden="true">
<circle cx="32" cy="5" r="3.5"/><path d="M32 9v4"/><circle cx="32" cy="36" r="23"/><circle cx="32" cy="36" r="19" stroke-width="1"/>
<path stroke-width="1.5" d="M32 19v3M32 50v3M15 36h3M46 36h3"/>
<path class="hand" d="M32 36V24"/><path class="hand" d="M32 36h9"/></svg>"""


TEMPLATES["offline.html"] = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hors ligne – {{ app_name }}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/static/style.css?v={{ css_v }}">
</head>
<body>
<header class="top"><div class="wrap"><a class="logo" href="/">{{ app_name }}</a></div></header>
<main id="contenu" class="wrap"><p id="ready" class="muted small" role="status"></p><div id="app"></div></main>
<footer><div class="wrap"><p class="legal">© {{ year }} <strong>{{ creator }}</strong></p></div></footer>
<script src="/static/offline.js?v={{ off_v }}" defer></script>
</body>
</html>
"""
