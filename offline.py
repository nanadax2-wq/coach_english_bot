"""Mode hors ligne : page autonome et son script, mis en cache par le service worker.

Tout est calculé ici à partir de core.VERBS ; le navigateur n'a plus besoin du serveur ensuite.
Aucun point n'est enregistré : les scores hors ligne ne comptent pas au classement.
"""

from __future__ import annotations

import json

import core


def _data() -> str:
    verbs = [
        {
            "g": v["group"],
            # mot affiché selon la forme donnée : base, prétérit, participe, français
            "w": [v["base"], v["past_all"][0], v["pp_all"][0], core.first_fr(v)],
            "d": [v["base"], core.fmt_past(v), core.fmt_pp(v), v["fr"]],
            # réponses acceptées, déjà normalisées comme sur le site
            "a": [
                [core.normalize(v["base"])],
                sorted({f for x in v["past_all"] for f in core.accepted_forms(x)}),
                sorted({f for x in v["pp_all"] for f in core.accepted_forms(x)}),
                sorted({f for x in [v["fr"], *v.get("alt_fr", [])] for f in core.accepted_forms(x)}),
            ],
        }
        for v in core.VERBS
    ]
    return json.dumps({"verbs": verbs, "groups": core.GROUP_PLAIN}, ensure_ascii=False, separators=(",", ":"))


_JS = r"""
(function(){
  'use strict';
  var D = __DATA__;
  var EN = false;
  try { EN = localStorage.getItem('lang') === 'en'; } catch(e) {}
  var T = function(fr, en){ return EN ? en : fr; };
  document.documentElement.lang = EN ? 'en' : 'fr';
  var GROUPS_EN = {'1':'Same form (base = past = participle)','2':'Past = past participle','3':'Past participles in -EN','4':'I – A – U pattern','5':'Other irregular verbs'};
  var LABELS = [T('Base','Base form'), T('Prétérit','Past simple'), T('Participe passé','Past participle'), T('Traduction','Translation')];
  var app = document.getElementById('app'), group = '', set = [];

  function el(tag, attrs, children){
    var n = document.createElement(tag), k;
    for(k in attrs || {}){
      if(k === 'text') n.textContent = attrs[k];
      else if(k === 'click') n.addEventListener('click', attrs[k]);
      else n.setAttribute(k, attrs[k]);
    }
    (children || []).forEach(function(c){ n.appendChild(c); });
    return n;
  }
  function show(nodes){ app.textContent = ''; nodes.forEach(function(n){ app.appendChild(n); }); window.scrollTo(0, 0); }
  function button(label, fn, ghost){ return el('button', {type:'button', 'class': ghost ? 'btn ghost' : 'btn', text:label, click:fn}); }
  function row(nodes){ return el('p', {}, nodes.reduce(function(all, n){ all.push(n, document.createTextNode(' ')); return all; }, [])); }
  function norm(s){ return s.trim().toLowerCase().replace(/[’‘]/g, "'").normalize('NFD').replace(/[\u0300-\u036f]/g, '').split(/\s+/).join(' '); }
  function shuffle(a){ for(var i = a.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
  function draw(){ return shuffle(D.verbs.filter(function(v){ return !group || v.g === group; })).slice(0, 10); }

  function say(text){
    if(!window.speechSynthesis){ alert(T('Ce téléphone ne propose pas la voix hors ligne.', 'This phone has no offline voice.')); return; }
    var u = new SpeechSynthesisUtterance(text.replace(/\//g, ', '));
    u.lang = 'en-GB'; u.rate = 0.85;
    u.onerror = function(e){ if(e.error !== 'interrupted' && e.error !== 'canceled') alert(T('La voix n\'est pas disponible hors ligne sur cet appareil.', 'Audio is not available offline on this device.')); };
    speechSynthesis.cancel(); speechSynthesis.speak(u);
  }

  function table(verbs, listen){
    var body = el('tbody', {}, verbs.map(function(v){
      var first = el('td', {'class':'b', text:v.d[0]});
      if(listen) first.appendChild(el('button', {type:'button', 'class':'btn ghost small', text:'🔊', 'aria-label':T('Écouter','Listen') + ' ' + v.d[0], click:function(){ say(v.d[0] + ', ' + v.d[1] + ', ' + v.d[2]); }}));
      return el('tr', {}, [first, el('td', {text:v.d[1]}), el('td', {text:v.d[2]}), el('td', {'class':'fr', text:v.d[3]})]);
    }));
    return el('div', {'class':'offline-table'}, [el('table', {'class':'verbs'}, [el('thead', {}, [el('tr', {}, LABELS.map(function(l){ return el('th', {text:l}); }))]), body])]);
  }

  function menu(){
    var select = el('select', {id:'g'}, [el('option', {value:'', text:T('Tous les verbes','All verbs')})].concat(Object.keys(D.groups).map(function(k){
      return el('option', {value:k, text: EN ? GROUPS_EN[k] : D.groups[k]});
    })));
    select.value = group;
    select.addEventListener('change', function(){ group = select.value; });
    show([
      el('h1', {text:T('Réviser sans Internet','Practise without Internet')}),
      el('p', {'class':'lede', text:T('Ici, rien ne consomme tes données. Les scores ne comptent pas au classement.', 'Nothing here uses your data. Scores do not count on the leaderboard.')}),
      el('div', {'class':'field'}, [el('label', {'for':'g', text:T('Groupe','Group')}), select]),
      row([button(T('Réviser 10 verbes','Study 10 verbs'), function(){ set = draw(); cards(); }),
           button(T('Examen blanc sur 20','Mock exam out of 20'), function(){ quiz(draw()); })]),
      row([button(T('Tous les verbes','All verbs'), list, true)])
    ]);
  }

  function cards(){
    show([el('h1', {text:T('10 verbes à apprendre','10 verbs to learn')}), table(set, true),
      row([button(T('Me tester sur ces verbes','Test me on these verbs'), function(){ quiz(shuffle(set.slice())); }),
           button(T('Retour','Back'), menu, true)])]);
  }

  function list(){
    var input = el('input', {type:'search', id:'q', autocomplete:'off'}), box = el('div', {});
    function filter(){
      var q = norm(input.value);
      box.textContent = '';
      box.appendChild(table(D.verbs.filter(function(v){ return (!group || v.g === group) && (!q || norm(v.d.join(' ')).indexOf(q) !== -1); }), true));
    }
    input.addEventListener('input', filter);
    show([el('h1', {text:T('Tous les verbes','All verbs')}), row([button(T('Retour','Back'), menu, true)]),
      el('div', {'class':'field'}, [el('label', {'for':'q', text:T('Rechercher','Search')}), input]), box]);
    filter();
  }

  function quiz(verbs){
    var i = 0, good = 0;
    function ask(){
      var v = verbs[i], mode = Math.floor(Math.random() * 4), asked = [0,1,2,3].filter(function(f){ return f !== mode; });
      var inputs = asked.map(function(f){ return el('input', {type:'text', id:'f' + f, autocomplete:'off', autocapitalize:'none', spellcheck:'false', required:''}); });
      var form = el('form', {'class':'answers'}, asked.map(function(f, n){ return el('div', {'class':'field'}, [el('label', {'for':'f' + f, text:LABELS[f]}), inputs[n]]); }));
      form.appendChild(el('button', {type:'submit', 'class':'btn', text:T('Valider','Check')}));
      form.addEventListener('submit', function(e){
        e.preventDefault();
        var word = norm(v.w[mode]);
        var same = D.verbs.filter(function(x){ return norm(x.w[mode]) === word; });
        var ok = same.some(function(x){ return asked.every(function(f, n){ return x.a[f].indexOf(norm(inputs[n].value)) !== -1; }); });
        if(ok) good++;
        i++;
        show([el('div', {'class': ok ? 'flash' : 'flash err', role:'alert', text: ok ? T('Juste.','Correct.') : T('Pas tout à fait. Réponse : ','Not quite. Answer: ') + same.map(function(x){ return x.d.join(' — '); }).join(T('  ou  ','  or  '))}),
          row([button(i < verbs.length ? T('Question suivante','Next question') : T('Voir ma note','See my score'), i < verbs.length ? ask : end)])]);
      });
      show([el('p', {'class':'muted', text:'Question ' + (i + 1) + ' / ' + verbs.length}), el('p', {'class':'muted', text:LABELS[mode]}), el('h1', {text:v.w[mode]}), form, row([button(T('Arrêter','Stop'), menu, true)])]);
      inputs[0].focus();
    }
    function end(){
      show([el('h1', {text:T('Ta note : ','Your score: ') + Math.round(good * 20 / verbs.length) + ' / 20'}),
        row([button(T('Recommencer','Start again'), function(){ quiz(shuffle(verbs)); }), button(T('Retour','Back'), menu, true)])]);
    }
    ask();
  }

  menu();

  // confirme à l'élève que la page est bien enregistrée dans son téléphone
  var status = document.getElementById('ready');
  if('serviceWorker' in navigator && window.caches){
    navigator.serviceWorker.register('/sw.js').catch(function(){});
    navigator.serviceWorker.ready.then(function(){ return caches.match('/hors-ligne'); }).then(function(hit){
      if(hit) status.textContent = T('✓ Enregistré sur ce téléphone : disponible sans Internet.', '✓ Saved on this phone: works without Internet.');
    });
  }
})();
"""

JS = _JS.replace("__DATA__", _data())
