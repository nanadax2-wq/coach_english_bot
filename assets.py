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
/* thème élégant : ivoire, bleu nuit, vert profond, touche d'or */
:root{--paper:#fbf8f2;--surface:#ffffff;--ink:#16233a;--muted:#667085;--rule:#e8e1d2;--rule2:#d6cdb8;
  --accent:#1d4ed8;--accent-ink:#ffffff;--gold:#b98f35;--pen:#a8323e;--ok:#1d4ed8;--wash:#f3eee2;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif}
@media (prefers-color-scheme:dark){:root{--paper:#101827;--surface:#172136;--ink:#f3eee2;--muted:#a3acbd;--rule:#27324a;--rule2:#3a4662;
  --accent:#60a5fa;--accent-ink:#0b1120;--gold:#d8b45c;--pen:#ff8a93;--ok:#60a5fa;--wash:#1d2940}}
h1,h2,.logo,.prompt,.mark,.game .word,.index .t{font-family:var(--serif);font-weight:600;letter-spacing:-.01em}
.logo{font-size:1.25rem}
.btn{border-radius:10px;min-height:48px;padding:.65rem 1.3rem}
.btn:hover{box-shadow:0 8px 20px -10px var(--accent)}
.btn.speak{background:var(--accent);color:var(--accent-ink);padding:.65rem 1.3rem}
input[type=text],input[type=password],input[type=search],select{background:var(--surface);border-radius:10px;min-height:50px}
.votd,.note,.fb,.scroll,table.board,dl.ledger{border-radius:14px;background:var(--surface)}
.votd{border-top:3px solid var(--gold)}
.index{border:0;border-radius:0;overflow:visible;display:grid;gap:10px}
.index a.item,.index form.item{background:var(--surface);border:1px solid var(--rule);border-radius:14px;padding:16px 18px}
.index>:first-child{border-top:1px solid var(--rule)}
.index a.item:hover{background:var(--surface);border-color:var(--gold)}
.index form.item{display:flex;justify-content:space-between;align-items:center;gap:16px}
.index .t{font-size:1.2rem}
.progress{height:3px}
.prompt,.mark{color:var(--ink)}
.mark{text-align:center}

/* sceau de réponse : coche ou croix */
.mascot{display:none;width:64px;height:64px;flex:none;margin:0 auto 10px;fill:none;stroke:var(--ok);stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.mascot.is-happy,.mascot.is-sad{display:block}
.mascot .yes-mark,.mascot .no-mark{display:none;stroke-width:4;stroke-dasharray:1;animation:draw .5s .15s ease-out both}
.mascot.is-happy .yes-mark,.mascot.is-sad .no-mark{display:inline}
.mascot.is-sad{stroke:var(--pen)}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
.fb .mascot{grid-row:span 2;width:44px;height:44px;margin:0}
.fb.good,.fb.wrong{display:grid;grid-template-columns:auto 1fr;column-gap:14px;align-items:center;padding:14px}

/* mini-jeu : chaque verbe se complète en trois étapes */
.game{text-align:center;margin:0 0 24px}
.game p{margin:0 auto 8px}
.game .word{font-size:2.8rem;line-height:1.1;margin-top:18px}
.game .q{font-weight:600}
.steps{display:flex;list-style:none;padding:0;margin:20px auto;max-width:18rem}
.steps li{flex:1;position:relative;font-size:.8rem;color:var(--muted);padding-top:24px}
.steps li::before{content:"";position:absolute;top:2px;left:50%;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:var(--paper);border:2px solid var(--rule2);z-index:1;transition:background-color .3s,border-color .3s}
.steps li+li::after{content:"";position:absolute;top:8px;right:50%;width:100%;height:2px;background:var(--rule2)}
.steps li.done::before{background:var(--accent);border-color:var(--accent)}
.steps li.done::after{background:var(--accent)}
.steps li.now{color:var(--ink);font-weight:600}
.steps li.now::before{border:3px solid var(--gold)}
.choices{display:grid;gap:10px;margin:14px 0}
.choice{font:500 1.15rem var(--serif);color:var(--ink);background:var(--surface);border:1px solid var(--rule2);border-radius:12px;min-height:54px;cursor:pointer;animation:rise .35s ease-out both}
.choice:hover{border-color:var(--gold)}
.choice:disabled{cursor:default;opacity:.45}
.choice.yes{opacity:1;background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.choice.bad{opacity:1;border-color:var(--pen);color:var(--pen);animation:shake .45s}
[hidden]{display:none!important}

.confetti{position:fixed;left:50%;top:40%;width:8px;height:8px;border-radius:50%;pointer-events:none;z-index:10}

/* voyage dans le temps : montre à gousset, billets, nuit étoilée en mode sombre */
.mascot,.mascot.is-happy,.mascot.is-sad{display:block}
.mascot{width:92px;height:92px;stroke:var(--gold);stroke-width:2}
.mascot .hand{stroke:var(--ink);stroke-width:2.5;transform-origin:32px 36px}
.mascot.is-happy{stroke:var(--ok)}.mascot.is-sad{stroke:var(--pen);animation:shake .45s}
.mascot.is-happy .hand{animation:rewind 1.1s cubic-bezier(.3,0,.2,1) both}
@keyframes rewind{to{transform:rotate(-720deg)}}
.fb .mascot{width:50px;height:50px}
.index a.item,.index form.item{position:relative;padding-left:28px;padding-right:28px}
.index .item::before,.index .item::after{content:"";position:absolute;top:50%;width:16px;height:16px;margin-top:-8px;border-radius:50%;background:var(--paper);border:1px solid var(--rule)}
.index .item::before{left:-9px;clip-path:inset(0 0 0 50%)}.index .item::after{right:-9px;clip-path:inset(0 50% 0 0)}
.votd{border:1px dashed var(--gold)}
.confetti{width:12px;height:12px;border-radius:0;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%)}
@media (prefers-color-scheme:dark){body{background:radial-gradient(1px 1px at 20% 30%,#fff6,transparent),radial-gradient(1px 1px at 70% 65%,#fff4,transparent),radial-gradient(1.5px 1.5px at 45% 85%,#d8b45c66,transparent),var(--paper);background-size:190px 230px,140px 170px,260px 310px,auto}}

/* menu : tout visible, chaque rubrique ressemble à un bouton */
nav.menu{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;overflow:visible;white-space:normal;margin:10px 0 12px}
nav.menu a{display:flex;align-items:center;justify-content:center;min-height:44px;padding:4px 2px;font-size:.82rem;font-weight:600;color:var(--ink);background:var(--surface);border:1px solid var(--rule2);border-radius:10px;box-shadow:0 2px 0 var(--rule2);text-align:center}
nav.menu a:hover{border-color:var(--accent)}
nav.menu a:active{transform:translateY(2px);box-shadow:none}
nav.menu a[aria-current=page]{background:var(--accent);border-color:var(--accent);color:var(--accent-ink);box-shadow:none}
@media (min-width:700px){nav.menu{grid-template-columns:repeat(8,1fr)}}

/* page des jeux */
.picks{display:grid;gap:10px;margin:0 0 24px}
.pick{text-align:left;font:inherit;color:var(--ink);background:var(--surface);border:1px solid var(--rule2);border-radius:14px;padding:14px 18px;cursor:pointer;box-shadow:0 3px 0 var(--rule2)}
.pick b{display:block;font:600 1.15rem var(--serif)}
.pick span{color:var(--muted);font-size:.9rem}
.pick[aria-pressed=true]{border:2px solid var(--gold);box-shadow:0 3px 0 var(--gold)}
.play{text-align:center}
.play p{margin:0 auto 10px}
.board-mem{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.mem{min-height:84px;font:600 1.05rem var(--serif);background:var(--accent);color:transparent;border:1px solid var(--accent);border-radius:12px;cursor:pointer;overflow-wrap:anywhere;transition:transform .2s,background-color .2s}
.mem.open{background:var(--surface);color:var(--ink);border-color:var(--gold);animation:pop .3s ease-out}
.mem.found{background:var(--wash);color:var(--ok);border-color:var(--ok)}
.big{font:600 2rem var(--serif)}
.pair{display:flex;gap:10px;justify-content:center}
.pair .btn{flex:1}
.letters{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:16px 0}
.letter{width:48px;height:52px;font:600 1.3rem var(--serif);color:var(--ink);background:var(--surface);border:1px solid var(--rule2);border-radius:10px;box-shadow:0 3px 0 var(--rule2);cursor:pointer}
.letter:disabled{opacity:.25;box-shadow:none}
.letter.bad{border-color:var(--pen);color:var(--pen);animation:shake .4s}

/* verbe du jour : titre en bandeau en haut de la case */
.votd{padding:0;overflow:hidden;border:2px solid var(--accent);box-shadow:0 12px 28px -18px var(--accent)}
.votd-title{display:flex;align-items:center;justify-content:center;gap:10px;margin:0 0 18px;padding:14px;background:var(--accent);color:var(--accent-ink);font:600 1.5rem var(--serif)}
.votd-title span{color:#ffd36b}
@media (prefers-color-scheme:dark){.votd-title span{color:var(--accent-ink)}}
.votd>.forms,.votd>.fr,.votd>.speak{margin-left:20px;margin-right:20px}
.votd>.speak{margin-bottom:18px}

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
    var colors = ['#b98f35','#d8b45c','#1d4ed8'];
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
  if(document.querySelector('[data-confetti]')) party(50);

  // mini-jeu de révision (entraînement libre : aucun point enregistré)
  var game = document.querySelector('[data-game]');
  if(game){
    var $ = function(s){ return game.querySelector(s); };
    var verbs = Array.prototype.map.call(document.querySelectorAll('tr[data-base]'), function(r){
      return {base:r.getAttribute('data-base'), fr:r.getAttribute('data-fr'), past:r.getAttribute('data-past'), pp:r.getAttribute('data-pp')};
    });
    var list = document.querySelector('[data-list]'), start = document.querySelector('[data-play]');
    var box = $('.choices'), next = $('[data-next]'), mascot = $('.mascot'), bar = $('.progress i');
    var queue, n, score, total;
    var steps = game.querySelectorAll('.steps li');
    var mark = function(done){ Array.prototype.forEach.call(steps, function(s, i){ s.className = i < done ? 'done' : (i === done ? 'now' : ''); }); };
    var shuffle = function(x){ for(var i = x.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), t = x[i]; x[i] = x[j]; x[j] = t; } return x; };
    var mood = function(m){ mascot.setAttribute('class','mascot'); void mascot.getBoundingClientRect(); if(m) mascot.setAttribute('class','mascot is-' + m); };
    var ask = function(){
      box.textContent = ''; next.hidden = true; mood('');
      bar.style.width = (n * 100 / total) + '%';
      $('.one').hidden = n === total;
      if(n === total){
        var good = score * 2 >= total;
        $('.q').textContent = score + '/' + total;
        $('.msg').textContent = good ? 'Retour au présent : très beau voyage.' : 'Encore un voyage pour les ancrer.';
        mood(good ? 'happy' : 'sad'); if(score * 5 >= total * 4) party(50);
        next.textContent = 'Recommencer'; next.hidden = false; return;
      }
      var v = queue[Math.floor(n / 2)], key = n % 2 ? 'pp' : 'past', answer = v[key], options = [answer];
      var pool = [v.base, v.past, v.pp];
      verbs.forEach(function(o){ pool.push(o[key]); });
      shuffle(pool).forEach(function(w){ if(options.length < 3 && options.indexOf(w) < 0) options.push(w); });
      $('.word').textContent = v.base; $('.fr').textContent = v.fr; mark(1 + n % 2);
      $('.q').textContent = key === 'pp' ? 'Avec « have », « ' + v.base + ' » devient… ?' : 'Hier, « ' + v.base + ' » devient… ?';
      $('.msg').textContent = '';
      shuffle(options).forEach(function(w){
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'choice'; b.textContent = w;
        b.onclick = function(){
          var ok = w === answer; if(ok) score++;
          Array.prototype.forEach.call(box.children, function(c){ c.disabled = true; if(c.textContent === answer) c.classList.add('yes'); });
          if(!ok) b.classList.add('bad');
          mood(ok ? 'happy' : 'sad'); mark(2 + n % 2);
          $('.msg').textContent = ok ? 'Exact.' : 'La bonne forme : « ' + answer + ' ».';
          n++; bar.style.width = (n * 100 / total) + '%';
          next.textContent = 'Continuer'; next.hidden = false;
        };
        box.appendChild(b);
      });
    };
    var play = function(){ queue = shuffle(verbs.slice()); total = queue.length * 2; n = 0; score = 0; list.hidden = true; start.hidden = true; game.hidden = false; ask(); window.scrollTo(0, 0); };
    start.hidden = false;
    start.addEventListener('click', play);
    next.addEventListener('click', function(){ if(n === total && next.textContent === 'Recommencer') play(); else ask(); });
  }
  // page des jeux : mémoire, vrai ou faux, lettres mélangées (aucun point enregistré)
  var arena = document.querySelector('[data-arena]');
  if(arena){
    var data = Array.prototype.map.call(arena.querySelectorAll('[data-v]'), function(e){ return e.dataset; });
    var stage = arena.querySelector('.stage'), seal = arena.querySelector('.mascot'), timer = null, session = 0;
    var mix = function(x){ x = x.slice(); for(var i = x.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), t = x[i]; x[i] = x[j]; x[j] = t; } return x; };
    var el = function(tag, cls, text, parent){ var e = document.createElement(tag); if(cls) e.className = cls; if(text !== undefined) e.textContent = text; if(tag === 'button') e.type = 'button'; (parent || stage).appendChild(e); return e; };
    var feel = function(m){ seal.setAttribute('class','mascot'); void seal.getBoundingClientRect(); if(m) seal.setAttribute('class','mascot is-' + m); };
    var end = function(text, again){ clearInterval(timer); stage.textContent = ''; feel('happy'); el('p','big',text); el('button','btn','Rejouer').onclick = again; party(50); };
    var games = {
      memoire: function(){
        el('p','muted','Associe chaque verbe à son prétérit.');
        var info = el('p','','0 essai'), board = el('div','board-mem'), cards = [], first = null, busy = false, tries = 0, found = 0, mine = session;
        var chosen = mix(data).slice(0, 6);
        chosen.forEach(function(v, i){ cards.push({id:i, type:'base', text:v.base}, {id:i, type:'past', text:v.past}); });
        mix(cards).forEach(function(c){
          var b = el('button','mem', c.text, board);
          b.setAttribute('aria-label','Carte cachée');
          b.onclick = function(){
            if(busy || b.classList.contains('open') || b.classList.contains('found')) return;
            b.classList.add('open'); b.removeAttribute('aria-label');
            if(!first){ first = {b:b, c:c}; return; }
            var a = first; first = null; tries++; info.textContent = tries + (tries > 1 ? ' essais' : ' essai');
            if(a.c.id === c.id && a.c.type !== c.type){
              [a.b, b].forEach(function(x){ x.classList.remove('open'); x.classList.add('found'); });
              feel('happy');
              if(++found === chosen.length) setTimeout(function(){ if(mine === session) end('Trouvé en ' + tries + ' essais', function(){ run('memoire'); }); }, 600);
            } else {
              busy = true; feel('sad');
              setTimeout(function(){ [a.b, b].forEach(function(x){ x.classList.remove('open'); x.setAttribute('aria-label','Carte cachée'); }); busy = false; }, 1100);
            }
          };
        });
      },
      vrai: function(){
        var left = 45, score = 0, clock = el('p','muted','45 s'), q = el('p','big',''), row = el('div','pair'), note = el('p','',''), truth;
        var next = function(){
          var v = mix(data)[0], ok = v.ok.split('|').concat(v.past);
          var wrong = [v.pp, v.base].concat(data.map(function(o){ return o.past; })).filter(function(w){ return ok.indexOf(w) < 0; });
          truth = !wrong.length || Math.random() < .5;
          q.textContent = 'Hier : ' + v.base + ' → ' + (truth ? v.past : mix(wrong)[0]);
          q.dataset.answer = v.past;
        };
        ['Vrai','Faux'].forEach(function(label){
          el('button','btn', label, row).onclick = function(){
            var good = (label === 'Vrai') === truth; if(good) score++;
            feel(good ? 'happy' : 'sad');
            note.textContent = (good ? 'Exact. ' : 'Raté. ') + 'Prétérit : ' + q.dataset.answer + '. Score : ' + score;
            next();
          };
        });
        next();
        timer = setInterval(function(){ clock.textContent = --left + ' s'; if(left <= 0) end(score + ' bonne(s) réponse(s)', function(){ run('vrai'); }); }, 1000);
      },
      lettres: function(){
        var rounds = mix(data).slice(0, 5), n = 0, mine = session;
        var turn = function(){
          if(mine !== session) return;
          if(n === rounds.length){ end('Les ' + n + ' mots sont reconstruits', function(){ run('lettres'); }); return; }
          stage.textContent = ''; feel('');
          var v = rounds[n], word = v.first, pos = 0;
          el('p','muted','Mot ' + (n + 1) + ' sur ' + rounds.length);
          el('p','','Écris le prétérit de « ' + v.base + ' » (' + v.fr + ')');
          var out = el('p','big', new Array(word.length + 1).join('_ ')), box = el('div','letters');
          mix(word.split('')).forEach(function(ch){
            var b = el('button','letter', ch, box);
            b.onclick = function(){
              if(ch !== word[pos]){ b.classList.remove('bad'); void b.offsetWidth; b.classList.add('bad'); return; }
              b.disabled = true; pos++;
              out.textContent = word.slice(0, pos) + new Array(word.length - pos + 1).join(' _');
              if(pos === word.length){ n++; feel('happy'); setTimeout(turn, 900); }
            };
          });
        };
        turn();
      }
    };
    var run = function(name){
      clearInterval(timer); session++; stage.textContent = ''; feel('');
      Array.prototype.forEach.call(arena.querySelectorAll('.pick'), function(p){ p.setAttribute('aria-pressed', p.getAttribute('data-game-name') === name ? 'true' : 'false'); });
      games[name]();
      arena.querySelector('.play').hidden = false;
      arena.querySelector('.play').scrollIntoView({block:'start'});
    };
    Array.prototype.forEach.call(arena.querySelectorAll('.pick'), function(p){ p.onclick = function(){ run(p.getAttribute('data-game-name')); }; });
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