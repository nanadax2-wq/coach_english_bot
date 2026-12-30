"""Feuille de style, script et icône du site (servis depuis la mémoire : aucune ressource externe).

Direction visuelle : sobre et professionnelle. Fond blanc, texte gris foncé, un seul bleu, polices système.
"""

CSS = r"""
:root{
  --paper:#ffffff; --surface:#f8fafc; --ink:#0f172a; --muted:#64748b; --rule:#e2e8f0; --rule2:#cbd5e1;
  --accent:#1d4ed8; --accent-ink:#ffffff; --pen:#b91c1c; --ok:#15803d; --wash:#f1f5f9;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --serif:var(--sans);
  --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){
  :root{--paper:#0b1120;--surface:#111a2e;--ink:#e5e7eb;--muted:#94a3b8;--rule:#1e293b;--rule2:#334155;
  --accent:#60a5fa;--accent-ink:#0b1120;--pen:#f87171;--ok:#4ade80;--wash:#162036}
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.6 var(--sans);min-height:100vh;display:flex;flex-direction:column}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
h1,h2,h3{font-weight:650;line-height:1.2;margin:0 0 .6em;letter-spacing:-.015em}
h1{font-size:clamp(1.6rem,5vw,2.1rem)} h2{font-size:1.2rem} h3{font-size:1.05rem}
p{margin:0 0 1em;max-width:64ch}
ol,ul{max-width:64ch}
code{font-family:var(--mono);font-size:.92em;background:var(--wash);padding:.1em .4em;border-radius:4px}
.wrap{width:100%;max-width:46rem;margin:0 auto;padding:0 20px}
main.wrap{flex:1;padding-top:32px;padding-bottom:56px}
.skip{position:absolute;left:-999px}.skip:focus{left:10px;top:10px;background:var(--paper);padding:8px 12px;z-index:9}
.muted{color:var(--muted)}.small{font-size:.88rem}.right{text-align:right}

header.top{border-bottom:1px solid var(--rule);background:var(--paper)}
header.top .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:4px 24px;padding-top:12px;padding-bottom:0}
.logo{font-size:1.05rem;font-weight:700;color:var(--ink);margin-right:auto;letter-spacing:-.01em}
.logo:hover{text-decoration:none}
.who{display:flex;gap:14px;align-items:center;font-size:.92rem}
.who form{display:inline;margin:0}
nav.menu{width:100%;display:flex;gap:22px;overflow-x:auto;white-space:nowrap;scrollbar-width:none;margin-top:6px}
nav.menu::-webkit-scrollbar{display:none}
nav.menu a{color:var(--muted);font-size:.93rem;padding:8px 0;border-bottom:2px solid transparent}
nav.menu a:hover{color:var(--ink);text-decoration:none}
nav.menu a[aria-current=page]{color:var(--ink);border-bottom-color:var(--accent);font-weight:600}

footer{border-top:1px solid var(--rule);color:var(--muted);font-size:.9rem;padding:20px 0 30px}
footer .wrap{display:flex;gap:8px 28px;flex-wrap:wrap}
footer strong{color:var(--ink);font-weight:600}

.btn{display:inline-flex;align-items:center;justify-content:center;border:1px solid var(--accent);background:var(--accent);color:var(--accent-ink);font:600 .95rem var(--sans);padding:.6rem 1.1rem;border-radius:6px;cursor:pointer;min-height:42px}
.btn:hover{filter:brightness(1.08);text-decoration:none}
.btn.ghost{background:transparent;color:var(--accent)}
.btn.small{padding:.35rem .8rem;min-height:34px;font-size:.9rem}
.linkbtn,.speak{background:none;border:0;padding:0;font:inherit;color:var(--accent);cursor:pointer}
.linkbtn:hover,.speak:hover{text-decoration:underline}
.speak{font-size:.92rem}
.speak[aria-busy=true]{opacity:.45;cursor:progress}
.btn:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.row{display:flex;gap:10px 22px;flex-wrap:wrap;align-items:center}

.votd{margin:8px 0 24px;padding:20px;background:var(--surface);border:1px solid var(--rule);border-radius:10px}
.votd .forms{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.votd .word{display:block;font-weight:650;font-size:clamp(1.3rem,6.5vw,2rem);line-height:1.15;overflow-wrap:anywhere}
.votd .label{display:block;color:var(--muted);font-size:.8rem;margin-top:2px}
.votd .fr{color:var(--muted);margin:14px 0 6px}
.lede{font-size:1.08rem;color:var(--muted);max-width:40rem}
.signature{color:var(--muted);font-size:.92rem}

.index{margin:28px 0;border:1px solid var(--rule);border-radius:10px;overflow:hidden}
.index a.item,.index form.item{display:block;padding:14px 18px;border-top:1px solid var(--rule);color:var(--ink)}
.index > :first-child{border-top:0}
.index a.item:hover{background:var(--surface);text-decoration:none}
.index .t{display:block;font-weight:600}
.index .d{display:block;color:var(--muted);font-size:.92rem}
.note{background:var(--surface);border:1px solid var(--rule);border-radius:8px;padding:12px 16px;margin:0 0 16px;max-width:64ch}
.note p{margin:0 0 4px}

.scroll{overflow-x:auto;margin:0 0 20px;border:1px solid var(--rule);border-radius:10px}
table.verbs{width:100%;border-collapse:collapse}
table.verbs th{font-weight:500;font-size:.82rem;color:var(--muted);text-align:left;padding:10px 14px;background:var(--surface);border-bottom:1px solid var(--rule)}
table.verbs td{padding:10px 14px;border-bottom:1px solid var(--rule);vertical-align:baseline}
table.verbs tr:last-child td{border-bottom:0}
table.verbs td.b{font-weight:650}
table.verbs td.fr{color:var(--muted)}

.field{margin:0 0 18px;max-width:26rem}
label{display:block;font-size:.88rem;font-weight:500;margin:0 0 6px}
input[type=text],input[type=password],input[type=search],select{width:100%;font:1rem var(--sans);color:var(--ink);background:var(--paper);border:1px solid var(--rule2);border-radius:6px;padding:.6rem .75rem;min-height:44px}
input::placeholder{color:var(--muted);opacity:.7}
.hp{position:absolute;left:-5000px;height:0;width:0;overflow:hidden}
.flash{background:var(--surface);border:1px solid var(--rule);border-left:3px solid var(--accent);border-radius:6px;padding:10px 14px;margin:0 0 22px;max-width:64ch}
.flash.err{border-left-color:var(--pen);color:var(--pen)}

.progress{height:4px;background:var(--rule);border-radius:2px;margin:8px 0 28px;overflow:hidden}
.progress i{display:block;width:0;height:100%;background:var(--accent)}
.qhead{display:flex;justify-content:space-between;color:var(--muted);font-size:.9rem}
.prompt{font-size:clamp(2rem,9vw,3rem);font-weight:700;line-height:1.1;letter-spacing:-.02em;margin:4px 0 8px;overflow-wrap:anywhere}
.ask{color:var(--muted);margin-bottom:16px}
.answers{display:grid;gap:4px 20px;grid-template-columns:repeat(auto-fit,minmax(11rem,1fr));margin:12px 0 6px}
.answers .field{margin-bottom:12px}
.fb{margin:0 0 24px;padding:10px 14px;border:1px solid var(--rule);border-left:3px solid var(--ok);border-radius:6px;background:var(--surface);max-width:64ch}
.fb.wrong{border-left-color:var(--pen)}
.fb.skip{border-left-color:var(--muted)}
.fb b{font-weight:650}
.fb.wrong b{color:var(--pen)}
.fb small{display:block;color:var(--ink);font-size:.95rem;margin-top:2px}
.mark{font-size:clamp(3rem,14vw,4.5rem);font-weight:700;letter-spacing:-.03em;line-height:1;margin:6px 0 14px}

dl.ledger{margin:0 0 26px;max-width:36rem;border:1px solid var(--rule);border-radius:10px;overflow:hidden}
dl.ledger div{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:12px 16px;border-top:1px solid var(--rule)}
dl.ledger div:first-child{border-top:0}
dl.ledger dt{color:var(--muted)}
dl.ledger dd{margin:0;font-weight:650;font-size:1.1rem}
table.board{width:100%;border-collapse:collapse;margin-bottom:16px;border:1px solid var(--rule);border-radius:10px;overflow:hidden}
table.board td{padding:12px 14px;border-top:1px solid var(--rule);vertical-align:baseline}
table.board tr:first-child td{border-top:0}
table.board .rk{width:2.6rem;color:var(--muted);font-weight:600}
table.board .nm{font-weight:600;overflow-wrap:anywhere}
table.board .pt{text-align:right;font-weight:650;white-space:nowrap}
table.board .days{display:block;font-weight:400;font-size:.8rem;color:var(--muted)}
.tabs{display:flex;gap:22px;margin:0 0 18px;border-bottom:1px solid var(--rule)}
.tabs a{color:var(--muted);padding:8px 0;border-bottom:2px solid transparent;margin-bottom:-1px}
.tabs a:hover{text-decoration:none;color:var(--ink)}
.tabs a[aria-current=page]{color:var(--ink);border-bottom-color:var(--accent);font-weight:600}
.cols{display:grid;gap:0 28px;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr))}

/* animations : discrètes, rapides, coupées si « réduire les animations » est activé */
@view-transition{navigation:auto}
::view-transition-old(root),::view-transition-new(root){animation-duration:.2s}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes shake{0%,100%{transform:none}20%{transform:translateX(-6px)}40%{transform:translateX(6px)}60%{transform:translateX(-4px)}80%{transform:translateX(3px)}}
@keyframes pop{0%{transform:scale(.97);opacity:0}60%{transform:scale(1.015)}100%{transform:none;opacity:1}}
@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
main.wrap>h1,main.wrap>.lede,main.wrap>.tabs,main.wrap>.qhead{animation:rise .4s ease-out both}
main.wrap>.lede{animation-delay:.05s}
.flash,.note{animation:fade .35s ease-out both}
.votd{animation:rise .45s .1s ease-out both}
.votd .form{animation:rise .5s ease-out both}
.votd .form:nth-child(1){animation-delay:.2s}.votd .form:nth-child(2){animation-delay:.3s}.votd .form:nth-child(3){animation-delay:.4s}
.index>*,table.board tr,dl.ledger>div{animation:rise .4s ease-out both}
table.verbs tbody tr{animation:fade .4s ease-out both}
.index>:nth-child(1),table.board tr:nth-child(1),dl.ledger>div:nth-child(1),table.verbs tbody tr:nth-child(1){animation-delay:.05s}
.index>:nth-child(2),table.board tr:nth-child(2),dl.ledger>div:nth-child(2),table.verbs tbody tr:nth-child(2){animation-delay:.1s}
.index>:nth-child(3),table.board tr:nth-child(3),dl.ledger>div:nth-child(3),table.verbs tbody tr:nth-child(3){animation-delay:.15s}
.index>:nth-child(4),table.board tr:nth-child(4),dl.ledger>div:nth-child(4),table.verbs tbody tr:nth-child(4){animation-delay:.2s}
.index>:nth-child(5),table.board tr:nth-child(5),dl.ledger>div:nth-child(5),table.verbs tbody tr:nth-child(5){animation-delay:.25s}
.index>:nth-child(n+6),table.board tr:nth-child(n+6),dl.ledger>div:nth-child(n+6),table.verbs tbody tr:nth-child(n+6){animation-delay:.3s}
.progress i{transform-origin:left;animation:grow .7s .1s ease-out both}
.prompt{animation:rise .35s .05s ease-out both}
.answers .field{animation:rise .4s ease-out both}
.answers .field:nth-child(1){animation-delay:.1s}.answers .field:nth-child(2){animation-delay:.18s}.answers .field:nth-child(3){animation-delay:.26s}
.fb.good{animation:pop .4s ease-out both}
.fb.wrong{animation:shake .45s ease-out both}
.fb.skip{animation:fade .35s ease-out both}
.mark{animation:pop .5s .1s ease-out both}
.speak[aria-busy=true]{opacity:1;animation:pulse 1s ease-in-out infinite}

/* retours au survol, au toucher et au focus */
.btn,.linkbtn,.speak,a,nav.menu a,.tabs a,input,select,.index a.item{transition:background-color .18s,color .18s,border-color .18s,box-shadow .18s,transform .15s,filter .18s}
.btn:hover{transform:translateY(-1px);box-shadow:0 4px 12px rgba(15,23,42,.18)}
.btn:active{transform:translateY(0) scale(.98);box-shadow:none}
.index .t{transition:transform .18s}
.index a.item:hover .t{transform:translateX(4px)}
table.verbs tbody tr{transition:background-color .15s}
table.verbs tbody tr:hover td{background:var(--surface)}
table.board tr:hover td{background:var(--surface)}
nav.menu a,.tabs a{position:relative}
input:focus,select:focus{border-color:var(--accent);box-shadow:0 0 0 3px color-mix(in srgb,var(--accent) 25%,transparent);outline:none}
/* thème « machine à remonter le temps » : nuit étoilée, ambre, billets de voyage */
:root{--paper:#14123a;--surface:#211d55;--ink:#fff6e0;--muted:#bdb6e6;--rule:#37317a;--rule2:#5a52a8;
  --accent:#ffb547;--accent-ink:#1b1440;--pen:#ff7a89;--ok:#55e6b5;--wash:#2a2566;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;color-scheme:dark}
body{background:radial-gradient(1.5px 1.5px at 20% 30%,#fff9,transparent),radial-gradient(1px 1px at 70% 60%,#fff7,transparent),radial-gradient(2px 2px at 45% 85%,#ffd88a88,transparent),radial-gradient(1px 1px at 90% 15%,#fff8,transparent),var(--paper);background-size:190px 230px,140px 170px,260px 310px,110px 130px,auto}
header.top{background:transparent}
h1,h2,.logo,.prompt,.mark,.game .q{font-family:var(--serif);letter-spacing:0}
.logo{color:var(--accent);font-style:italic;font-size:1.35rem}
h1{font-style:italic}
.btn{border-radius:999px;font-weight:700;min-height:50px;padding:.7rem 1.4rem;box-shadow:0 0 0 4px #ffb54733,0 0 22px #ffb54755}
.btn:hover{box-shadow:0 0 0 6px #ffb54733,0 0 30px #ffb54788}
.btn.ghost{box-shadow:none}
.btn.speak{padding:.7rem 1.4rem;color:var(--accent-ink);background:var(--accent)}
input[type=text],input[type=password],input[type=search],select{background:var(--surface);border-radius:4px;border-width:0 0 3px}
.votd{background:var(--surface);border:1px dashed var(--accent);border-radius:4px}
/* menus en billets : encoches sur les côtés */
.index{border:0;border-radius:0;overflow:visible;display:grid;gap:14px}
.index a.item,.index form.item{border:0;padding:18px 26px;color:#241a4d;background:var(--c,#ffe3ab);-webkit-mask:radial-gradient(circle 11px at 0 50%,#0000 97%,#000) left/51% 100% no-repeat,radial-gradient(circle 11px at 100% 50%,#0000 97%,#000) right/51% 100% no-repeat;mask:radial-gradient(circle 11px at 0 50%,#0000 97%,#000) left/51% 100% no-repeat,radial-gradient(circle 11px at 100% 50%,#0000 97%,#000) right/51% 100% no-repeat}
.index>:first-child{border:0}
.index>:nth-child(3n+2){--c:#c9f4e4}.index>:nth-child(3n){--c:#ffd3da}
.index a.item:hover{background:var(--c,#ffe3ab)}
.index form.item{display:flex;justify-content:space-between;align-items:center;gap:16px}
.index .t{font:italic 700 1.3rem var(--serif)}
.index .d,.index .muted{color:#4d427c}
.index .btn{background:#241a4d;color:#ffe3ab;box-shadow:none;border:0}
/* frise du temps */
.progress{height:6px;border-radius:3px;background:repeating-linear-gradient(90deg,var(--rule2) 0 8px,transparent 8px 14px)}
.progress i{background:var(--accent);box-shadow:0 0 12px var(--accent)}
.prompt{color:var(--accent)}

/* mascotte : une montre à gousset vivante */
.mascot{display:block;width:120px;height:120px;flex:none;margin:0 auto 8px;overflow:visible;animation:swing 3s ease-in-out infinite;transform-origin:50% 0}
.mascot .case{fill:var(--accent)}.mascot .face{fill:#fff6e0}.mascot .dot{fill:#241a4d}
.mascot .line{fill:none;stroke:#241a4d;stroke-width:4;stroke-linecap:round}
.mascot .hand{stroke:#c2571a;stroke-width:3;stroke-linecap:round;transform-origin:50px 56px}
.mascot .sad,.mascot .crack{display:none}
.mascot.is-happy{animation:hop .9s ease-out 2}
.mascot.is-happy .hand{animation:rewind .9s ease-in-out 2}
.mascot.is-sad{animation:glitch .5s steps(2) 2}
.mascot.is-sad .case{fill:#8d86c9}.mascot.is-sad .smile{display:none}.mascot.is-sad .sad,.mascot.is-sad .crack{display:inline}
@keyframes swing{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes hop{40%{transform:translateY(-26px) scale(1.1)}}
@keyframes rewind{to{transform:rotate(-720deg)}}
@keyframes glitch{25%{transform:translate(-9px,3px) skewX(14deg)}75%{transform:translate(9px,-3px) skewX(-14deg)}}
.fb .mascot{grid-row:span 2;width:70px;height:70px;margin:0}
.fb.good,.fb.wrong{display:grid;grid-template-columns:auto 1fr;column-gap:14px;align-items:center;font-size:1.15rem;padding:14px;border-width:2px;border-color:var(--ok)}
.fb.wrong{border-color:var(--pen)}
.mark{text-align:center;color:var(--accent);font-size:clamp(4rem,22vw,7rem);text-shadow:0 0 30px #ffb54777}

/* mini-jeu */
.game{text-align:center;margin:0 0 24px}
.game p{margin:0 auto 10px}
.game .q{font-size:1.5rem;font-weight:700}
.choices{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;margin:20px 0;perspective:600px}
.choice{font:italic 700 1.2rem var(--serif);color:var(--ink);background:var(--surface);border:2px solid var(--rule2);outline:1px dashed var(--rule2);outline-offset:4px;border-radius:50%;width:104px;height:104px;cursor:pointer;overflow-wrap:anywhere;animation:warp .5s ease-out both}
.choice:nth-child(2){animation-delay:.1s}.choice:nth-child(3){animation-delay:.2s}
@keyframes warp{from{opacity:0;transform:scale(.2) rotate(-180deg)}}
.choice:disabled{cursor:default;opacity:.35;animation:none}
.choice.yes{opacity:1;background:var(--ok);border-color:var(--ok);color:#0c2b22;box-shadow:0 0 30px var(--ok);animation:pop .5s ease-out}
.choice.bad{opacity:1;border-color:var(--pen);color:var(--pen);animation:shake .45s}
[hidden]{display:none!important}

.confetti{position:fixed;left:50%;top:40%;width:14px;height:14px;pointer-events:none;z-index:10;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%)}

@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
  @view-transition{navigation:none}
}
"""

JS = r"""
(function(){
  'use strict';
  var current = null;
  document.addEventListener('click', function(ev){
    var btn = ev.target.closest('.speak');
    if(!btn) return;
    ev.preventDefault();
    if(btn.getAttribute('aria-busy') === 'true') return;
    var src = btn.getAttribute('data-src');
    if(!src) return;
    if(current){ try{ current.pause(); }catch(e){} }
    btn.setAttribute('aria-busy','true');
    var audio = new Audio(src);
    current = audio;
    var done = function(){ btn.removeAttribute('aria-busy'); };
    audio.addEventListener('ended', done);
    audio.addEventListener('error', function(){ done(); alert('La voix est indisponible pour le moment. Réessaie dans un instant.'); });
    audio.play().catch(function(){ done(); });
  });
  var reduce = window.matchMedia('(prefers-reduced-motion:reduce)').matches;
  if(!reduce){
    var nodes = document.querySelectorAll('[data-count]');
    Array.prototype.forEach.call(nodes, function(el){
      var target = parseInt(el.getAttribute('data-count'), 10);
      if(isNaN(target) || target <= 0) return;
      var suffix = el.getAttribute('data-suffix') || '';
      var start = null, duration = 700;
      el.textContent = '0' + suffix;
      function step(ts){
        if(start === null) start = ts;
        var t = Math.min(1, (ts - start) / duration);
        var eased = 1 - Math.pow(1 - t, 3);
        el.textContent = Math.round(target * eased) + suffix;
        if(t < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    });
  }
  // barre de progression : la CSP bloque les attributs style, on passe par le script
  var bar = document.querySelector('[data-percent]');
  if(bar) bar.style.width = bar.getAttribute('data-percent') + '%';
  // confettis
  function party(n){
    if(reduce || !document.body.animate) return;
    var colors = ['#ffb547','#fff6e0','#55e6b5','#ff7a89'];
    for(var i = 0; i < n; i++){
      (function(i){
        var p = document.createElement('i');
        p.className = 'confetti';
        p.setAttribute('aria-hidden','true');
        var angle = Math.random() * 6.283, far = 30 + Math.random() * 60;
        p.style.background = colors[i % colors.length];
        document.body.appendChild(p);
        p.animate([
          {transform:'translate(0,0) scale(.2)', opacity:1},
          {transform:'translate(' + (Math.cos(angle) * far) + 'vw,' + (Math.sin(angle) * far) + 'vh) scale(' + (1 + Math.random()) + ') rotate(180deg)', opacity:0}
        ], {duration:1100 + Math.random() * 900, delay:Math.random() * 500, easing:'ease-out', fill:'backwards'})
        .onfinish = function(){ p.remove(); };
      })(i);
    }
  }
  if(document.querySelector('[data-confetti]')) party(130);

  // mini-jeu de révision (entraînement libre : aucun point enregistré)
  var game = document.querySelector('[data-game]');
  if(game){
    var $ = function(s){ return game.querySelector(s); };
    var verbs = Array.prototype.map.call(document.querySelectorAll('tr[data-base]'), function(r){
      return {base:r.getAttribute('data-base'), past:r.getAttribute('data-past'), pp:r.getAttribute('data-pp')};
    });
    var list = document.querySelector('[data-list]'), start = document.querySelector('[data-play]');
    var box = $('.choices'), next = $('[data-next]'), mascot = $('.mascot'), bar = $('.progress i');
    var queue, n, score;
    var shuffle = function(x){ for(var i = x.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), t = x[i]; x[i] = x[j]; x[j] = t; } return x; };
    var mood = function(m){ mascot.setAttribute('class','mascot'); void mascot.getBoundingClientRect(); if(m) mascot.setAttribute('class','mascot is-' + m); };
    var ask = function(){
      box.textContent = ''; next.hidden = true; mood('');
      bar.style.width = (n * 100 / queue.length) + '%';
      if(n === queue.length){
        var good = score * 2 >= queue.length;
        $('.q').textContent = score + '/' + queue.length;
        $('.msg').textContent = good ? 'Voyage réussi, retour au présent !' : 'La machine a calé. On repart ?';
        mood(good ? 'happy' : 'sad'); if(score * 5 >= queue.length * 4) party(130);
        next.textContent = 'Repartir'; next.hidden = false; return;
      }
      var v = queue[n], key = n % 2 ? 'pp' : 'past', answer = v[key], options = [answer];
      var pool = [v.base, v.past, v.pp];
      verbs.forEach(function(o){ pool.push(o[key]); });
      shuffle(pool).forEach(function(w){ if(options.length < 3 && options.indexOf(w) < 0) options.push(w); });
      $('.q').textContent = key === 'pp' ? 'Après « have », « ' + v.base + ' » devient… ?' : 'Hier, « ' + v.base + ' » devient… ?';
      $('.msg').textContent = '';
      shuffle(options).forEach(function(w){
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'choice'; b.textContent = w;
        b.onclick = function(){
          var ok = w === answer; if(ok) score++;
          Array.prototype.forEach.call(box.children, function(c){ c.disabled = true; if(c.textContent === answer) c.classList.add('yes'); });
          if(!ok) b.classList.add('bad');
          mood(ok ? 'happy' : 'sad'); if(ok) party(25);
          $('.msg').textContent = ok ? 'Saut réussi !' : 'Raté : c\'était « ' + answer + ' ».';
          n++; bar.style.width = (n * 100 / queue.length) + '%';
          next.textContent = 'Continuer'; next.hidden = false;
        };
        box.appendChild(b);
      });
    };
    var play = function(){ queue = shuffle(verbs.slice()); n = 0; score = 0; list.hidden = true; start.hidden = true; game.hidden = false; ask(); window.scrollTo(0, 0); };
    start.hidden = false;
    start.addEventListener('click', play);
    next.addEventListener('click', function(){ if(n === queue.length && next.textContent === 'Repartir') play(); else ask(); });
  }
  var first = document.querySelector('[data-autofocus]');
  if(first && window.matchMedia('(min-width:700px)').matches){ first.focus(); }
})();
"""

FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="8" fill="#1d4ed8"/>'
    '<text x="32" y="43" font-family="Arial,sans-serif" font-size="30" '
    'font-weight="700" text-anchor="middle" fill="#ffffff">go</text></svg>'
)