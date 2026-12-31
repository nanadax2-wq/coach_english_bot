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
nav.menu a:last-child{grid-column:span 2}
@media (min-width:700px){nav.menu{grid-template-columns:repeat(7,1fr)}nav.menu a:last-child{grid-column:auto}}

/* verbe du jour : titre en bandeau en haut de la case */
.votd{padding:0;overflow:hidden;border:2px solid var(--accent);box-shadow:0 12px 28px -18px var(--accent)}
.votd-title{display:flex;align-items:center;justify-content:center;gap:10px;margin:0 0 18px;padding:14px;background:var(--accent);color:var(--accent-ink);font:600 1.5rem var(--serif)}
.votd-title span{color:#ffd36b}
@media (prefers-color-scheme:dark){.votd-title span{color:var(--accent-ink)}}
.votd>.forms,.votd>.fr,.votd>.speak{margin-left:20px;margin-right:20px}
.votd>.speak{margin-bottom:18px}

/* bouton écouter */
.speak,.btn.speak,.speak[aria-busy=true]{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:.5rem 1.15rem;font:600 .95rem var(--sans);color:var(--accent-ink);background:var(--accent);border:2px solid var(--accent);border-radius:999px;box-shadow:0 8px 18px -10px var(--accent);cursor:pointer;opacity:1;animation:none}
.speak:hover{text-decoration:none;filter:brightness(1.1)}
.speak:active{transform:scale(.96)}
.speak::before{content:"";flex:none;width:20px;height:20px;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 9v6h4l5 4V5L8 9z' fill='black'/%3E%3Cpath d='M16.5 8.5a5 5 0 010 7M19 6a8.5 8.5 0 010 12'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 9v6h4l5 4V5L8 9z' fill='black'/%3E%3Cpath d='M16.5 8.5a5 5 0 010 7M19 6a8.5 8.5 0 010 12'/%3E%3C/svg%3E") center/contain no-repeat}
.speak[data-src$="slow=1"]{background:var(--surface);color:var(--accent);box-shadow:none}
.speak[data-state=loading]::before{-webkit-mask:none;mask:none;background:none;width:14px;height:14px;margin:0 3px;border:2px solid currentColor;border-right-color:transparent;border-radius:50%;animation:spin .7s linear infinite}
.speak[data-state=playing]::before{-webkit-mask:none;mask:none;width:4px;height:16px;margin:0 8px;border-radius:2px;box-shadow:-7px 0 0 currentColor,7px 0 0 currentColor;animation:wave .7s ease-in-out infinite alternate}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes wave{from{transform:scaleY(.35)}to{transform:scaleY(1)}}
[data-play]{margin-bottom:16px}
.listen{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0 0 18px}
.listen .speak{min-height:56px;padding:.5rem .6rem}
.game [data-one]{margin:0 auto 12px;display:flex;width:max-content}
/* dans la liste des verbes : bouton rond, sans texte */
table.verbs .speak{width:44px;height:44px;padding:0;gap:0;font-size:0;box-shadow:none}
@media (max-width:480px){table.verbs th,table.verbs td{padding:8px 5px;font-size:.9rem;overflow-wrap:anywhere}table.verbs th{font-size:.75rem}table.verbs .speak{width:40px;height:40px;min-height:40px}}

/* en-tête : marque et compte, puis menu en une seule carte */
header.top{background:var(--surface);border-bottom:1px solid var(--rule)}
header.top .wrap{gap:10px 12px;padding-top:14px;padding-bottom:12px}
.logo{flex:1;min-width:0;font-size:1.2rem;line-height:1.2;color:var(--accent)}
.who{gap:8px}
.who .signin,.who .signup,.who .out,.account{display:inline-flex;align-items:center;gap:8px;min-height:38px;padding:0 14px;border:1px solid var(--rule2);border-radius:999px;background:var(--surface);color:var(--ink);font:600 .85rem var(--sans);cursor:pointer}
.who a:hover{text-decoration:none;border-color:var(--accent)}
.who .signup{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.account{padding-left:4px}
.avatar{display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:var(--accent);color:var(--accent-ink)}
.account .name{max-width:8.5rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
nav.menu{grid-template-columns:repeat(4,1fr);gap:2px;margin:2px 0 0;padding:6px;background:var(--paper);border:1px solid var(--rule);border-radius:18px}
nav.menu a{flex-direction:column;gap:4px;min-height:58px;padding:7px 0;font-size:.74rem;font-weight:600;color:var(--muted);background:none;border:0;border-radius:13px;box-shadow:none}
nav.menu a::before{content:"";width:22px;height:22px;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}
nav.menu a:hover{background:var(--wash);color:var(--ink)}
nav.menu a:active{transform:scale(.95)}
nav.menu a[aria-current=page]{background:var(--accent);color:var(--accent-ink)}
nav.menu a:last-child{grid-column:auto}
@media (min-width:700px){nav.menu{grid-template-columns:repeat(8,1fr)}}
nav.menu a[href="/"]{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M3%2011l9-8%209%208M5%2010v10h5v-6h4v6h5V10%27%2F%3E%3C%2Fsvg%3E")}
nav.menu a[href="/revision"]{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M12%206c-2-2-5-2-9-1v14c4-1%207-1%209%201%202-2%205-2%209-1V5c-4-1-7-1-9%201zM12%206v14%27%2F%3E%3C%2Fsvg%3E")}
nav.menu a[href="/verbes"]{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M9%206h12M9%2012h12M9%2018h12M4%206h.01M4%2012h.01M4%2018h.01%27%2F%3E%3C%2Fsvg%3E")}
nav.menu a[href="/examen"]{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M4%2020h4L19%209l-4-4L4%2016zM13%207l4%204%27%2F%3E%3C%2Fsvg%3E")}
nav.menu a[href="/difficiles"]{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M4%2012a8%208%200%201%200%202.5-5.8M4%204v5h5%27%2F%3E%3C%2Fsvg%3E")}
nav.menu a[href="/stats"]{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M5%2020v-7M12%2020V4M19%2020v-11%27%2F%3E%3C%2Fsvg%3E")}
nav.menu a[href="/classement"]{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M8%204h8v5a4%204%200%200%201-8%200zM8%206H4c0%203%202%204%204%204M16%206h4c0%203-2%204-4%204M12%2013v4M8%2020h8%27%2F%3E%3C%2Fsvg%3E")}
nav.menu a[href="/aide"]{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2712%27%20cy%3D%2712%27%20r%3D%279%27%2F%3E%3Cpath%20d%3D%27M9.5%209a2.5%202.5%200%201%201%203.5%202.3c-.7.3-1%20.9-1%201.7M12%2017h.01%27%2F%3E%3C%2Fsvg%3E")}

.install{background:var(--surface);border:2px solid var(--accent);border-radius:16px;padding:16px;margin:0 0 22px}
.install p{margin:0 0 10px}

/* bas de page : même carte et mêmes cases que le menu du haut */
footer{background:var(--surface);border-top:1px solid var(--rule);padding:18px 0 26px}
footer .wrap{display:block}
footer p{margin:0 auto;text-align:center}
footer .brand{font:600 1.1rem var(--serif);color:var(--accent);margin-bottom:12px}
footer .tiles{display:flex;flex-wrap:wrap;justify-content:center;gap:2px;padding:6px;background:var(--paper);border:1px solid var(--rule);border-radius:18px}
footer .tiles>*{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;width:calc(25% - 2px);min-height:58px;padding:7px 0;border:0;border-radius:13px;background:none;color:var(--muted);font:600 .74rem var(--sans);text-align:center;cursor:pointer}
footer .tiles>*::before{content:"";width:22px;height:22px;background:currentColor;-webkit-mask:var(--i,none) center/contain no-repeat;mask:var(--i,none) center/contain no-repeat}
footer .tiles>*:hover{background:var(--wash);color:var(--ink);text-decoration:none}
footer .tiles>*:active{transform:scale(.95)}
footer .tiles>[aria-current=page]{background:var(--accent);color:var(--accent-ink)}
footer .legal{margin-top:14px;font-size:.8rem;line-height:1.7}
@media (min-width:700px){footer .tiles>*{width:calc(12.5% - 2px)}}
footer .f-about{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2712%27%20cy%3D%2712%27%20r%3D%279%27%2F%3E%3Cpath%20d%3D%27M12%2011v6M12%207h.01%27%2F%3E%3C%2Fsvg%3E")}
footer .f-help{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2712%27%20cy%3D%2712%27%20r%3D%279%27%2F%3E%3Cpath%20d%3D%27M9.5%209a2.5%202.5%200%201%201%203.5%202.3c-.7.3-1%20.9-1%201.7M12%2017h.01%27%2F%3E%3C%2Fsvg%3E")}
footer .f-install{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M12%204v11M7%2011l5%205%205-5M5%2020h14%27%2F%3E%3C%2Fsvg%3E")}
footer .f-bot{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M5%208h14v11H5zM12%208V4M9%2013h.01M15%2013h.01M9%2016h6%27%2F%3E%3C%2Fsvg%3E")}
footer .f-facebook{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%279%27%20cy%3D%278%27%20r%3D%273%27%2F%3E%3Cpath%20d%3D%27M3%2020c0-4%203-6%206-6s6%202%206%206M16%205a3%203%200%200%201%200%206M18%2014c2%201%203%203%203%206%27%2F%3E%3C%2Fsvg%3E")}
footer .f-whatsapp{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M21%2012a8%208%200%200%201-11.800%207L4%2020l1-5A8%208%200%201%201%2021%2012z%27%2F%3E%3C%2Fsvg%3E")}
footer .f-telegram{--i:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%272%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M21%204L3%2011l6%202.5L11%2020l3-4%205%203zM9%2013.500L21%204%27%2F%3E%3C%2Fsvg%3E")}

@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
  @view-transition{navigation:none}
}
"""

JS = r"""
(function(){
  'use strict';
  // bouton écouter : chargement, lecture, puis retour au repos ; un second appui arrête
  var current = null;
  function stop(){
    if(!current) return;
    var c = current; current = null;
    c.audio.pause();
    c.btn.removeAttribute('aria-busy'); c.btn.removeAttribute('data-state');
  }
  document.addEventListener('click', function(ev){
    var btn = ev.target.closest('.speak');
    if(!btn) return;
    ev.preventDefault();
    var src = btn.getAttribute('data-src');
    var same = current && current.btn === btn;
    stop();
    if(same || !src) return;
    var audio = new Audio(src), mine = current = {audio:audio, btn:btn};
    btn.setAttribute('aria-busy','true'); btn.setAttribute('data-state','loading');
    audio.addEventListener('playing', function(){ if(current === mine) btn.setAttribute('data-state','playing'); });
    audio.addEventListener('ended', function(){ if(current === mine) stop(); });
    var fail = function(){
      if(current !== mine) return;
      stop(); alert('La voix est indisponible pour le moment. Réessaie dans un instant.');
    };
    audio.addEventListener('error', fail);
    audio.play().catch(fail);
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
    var queue, kinds, n, score, total, missed;
    var retry = $('[data-retry]'), one = $('[data-one]'), listen = document.querySelector('.listen');
    var KINDS = {
      past:{from:'base', ask:'Quel est le prétérit (past) ?'},
      pp:{from:'base', ask:'Quel est le participe passé ?'},
      fr:{from:'base', ask:'Que veut dire ce verbe ?'},
      base:{from:'fr', ask:'Quel est le verbe anglais ?'}
    };
    var shuffle = function(x){ for(var i = x.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), t = x[i]; x[i] = x[j]; x[j] = t; } return x; };
    var mood = function(m){ mascot.setAttribute('class','mascot'); void mascot.getBoundingClientRect(); if(m) mascot.setAttribute('class','mascot is-' + m); };
    var ask = function(){
      stop(); box.textContent = ''; next.hidden = true; retry.hidden = true; one.hidden = true; mood('');
      bar.style.width = (n * 100 / total) + '%';
      $('.one').hidden = n === total;
      if(n === total){
        var good = score * 2 >= total;
        $('.q').textContent = score + '/' + total;
        $('.msg').textContent = good ? 'Très bonne compréhension.' : 'Relis la liste puis recommence.';
        mood(good ? 'happy' : 'sad'); if(score * 5 >= total * 4) party(50);
        next.textContent = 'Recommencer'; next.hidden = false; retry.hidden = !missed.length; return;
      }
      var v = queue[n], key = kinds[n], answer = v[key], options = [answer];
      var pool = key === 'past' || key === 'pp' ? [v.base, v.past, v.pp] : [];
      verbs.forEach(function(o){ pool.push(o[key]); });
      shuffle(pool).forEach(function(w){ if(options.length < 3 && options.indexOf(w) < 0) options.push(w); });
      $('.word').textContent = v[KINDS[key].from];
      $('.q').textContent = KINDS[key].ask;
      $('.msg').textContent = '';
      shuffle(options).forEach(function(w){
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'choice'; b.textContent = w;
        b.onclick = function(){
          var ok = w === answer; if(ok) score++; else missed.push({verb:v, kind:key});
          Array.prototype.forEach.call(box.children, function(c){ c.disabled = true; if(c.textContent === answer) c.classList.add('yes'); });
          if(!ok) b.classList.add('bad');
          mood(ok ? 'happy' : 'sad');
          $('.msg').textContent = ok ? 'Exact.' : 'La bonne forme : « ' + answer + ' ».';
          one.setAttribute('data-src', '/voix/revision?v=' + encodeURIComponent(v.base)); one.hidden = false;
          n++; bar.style.width = (n * 100 / total) + '%';
          next.textContent = 'Continuer'; next.hidden = false;
        };
        box.appendChild(b);
      });
    };
    var play = function(){ queue = shuffle(verbs.slice()); kinds = []; while(kinds.length < queue.length) kinds = kinds.concat(shuffle(['past','pp','fr','base'])); kinds = shuffle(kinds.slice(0, queue.length)); begin(); };
    var begin = function(){ total = queue.length; n = 0; missed = []; score = 0; listen.hidden = true; list.hidden = true; start.hidden = true; game.hidden = false; ask(); window.scrollTo(0, 0); };
    start.hidden = false;
    start.addEventListener('click', play);
    // rejoue seulement les questions ratées, à l'identique
    retry.addEventListener('click', function(){
      var again = shuffle(missed.slice());
      queue = again.map(function(m){ return m.verb; }); kinds = again.map(function(m){ return m.kind; });
      score = 0; begin();
    });
    next.addEventListener('click', function(){ if(n === total && next.textContent === 'Recommencer') play(); else ask(); });
  }
  // installation sur l'écran d'accueil
  if('serviceWorker' in navigator) navigator.serviceWorker.register('/sw.js').catch(function(){});
  var box = document.querySelector('[data-install]');
  var standalone = window.matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  if(box && !standalone){
    var go = box.querySelector('[data-install-go]'), help = box.querySelector('[data-install-help]');
    var open = document.querySelector('[data-install-open]'), prompt = null;
    var seen = function(){ try{ return localStorage.getItem('install-non') === '1'; }catch(e){ return false; } };
    var ios = /iphone|ipad|ipod/i.test(navigator.userAgent);
    var reveal = function(){
      box.hidden = false; go.hidden = !prompt; help.hidden = !!prompt;
      help.textContent = ios ? 'Sur iPhone : touche le bouton Partager, puis « Sur l\'écran d\'accueil ».'
        : 'Ouvre le menu de ton navigateur, puis « Ajouter à l\'écran d\'accueil » ou « Installer l\'application ».';
    };
    open.hidden = false;
    open.addEventListener('click', function(){ reveal(); box.scrollIntoView({block:'center'}); });
    box.querySelector('[data-install-no]').addEventListener('click', function(){
      box.hidden = true; try{ localStorage.setItem('install-non', '1'); }catch(e){}
    });
    go.addEventListener('click', function(){
      if(!prompt) return;
      prompt.prompt(); prompt = null; box.hidden = true;
    });
    window.addEventListener('beforeinstallprompt', function(e){ e.preventDefault(); prompt = e; if(!seen()) reveal(); });
    window.addEventListener('appinstalled', function(){ box.hidden = true; open.hidden = true; });
    if(ios && !seen()) reveal();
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
# Icônes de l'application (PNG en base64 : toujours aucune ressource externe)
ICONS = {
    180: "iVBORw0KGgoAAAANSUhEUgAAALQAAAC0CAMAAAAKE/YAAAAAYFBMVEX////8/f73+f709/3x9P3q7/vi6PrX4PjO2ffF0fW7yfOyw/KpvPCgte+VrO2Op+yGoOp6l+hxkOdoieVgguNVeuJNdOBFbd89Z942YtwwXdsrWdomVdojU9kgUNgdTtieaQciAAADPUlEQVR42u3a2ZLiIBQG4OxmX8xmVt7/LVu7qmc8GEjMNJJM/VyaQj4BDweIwU5YDKCBBhpooIEGGmiggQYaaKCBBhpooIEGGmiggQYaaKCBBhpooIEGGmiggQYaaKCBBhpooIEGGmiggQYaaKCBBhroldIX0cUxLdePy+GNardrEl5c2zQdz4/yavwkuo1M40+xku7bYzyVbFGcegYtZnAdP4QeE5O2bRcb0E1gLBUnHz+B7i6vTcfTCnqIDVFxK/Xom7vUcjhL0a1nSEo6K0b3guYjGbp2DGmJZqXoORA1HIvRjW2slEgpOjc2FYLu3fUKuUJ0b+9AhxsqmI06dMLFuqTupr5JHRm6oo+suOqmoc25GOQrQw8WaSjofgYglKCpzr/9/DtyGu1LVeiCtv93WZhDIboS1WFX2gOq0CR0WN3zGLgidCSsw+iCc1ODHi1xWCsE6MkW1+mtvQHkDXQj6ZlB8INqUqejX0hGIVSDJr154R6Gy+hcFiJKkoOoQadkBeQeZstoMm8TPvciw9ArQZPRLGS9li3/d/k6jAT4RgmaAK7cw3oZTaL0SxIqf/r7aL6JdhlNksKa/0Z/5/KiGO1KJ4B07PRND+09Lf0jVged06ksfGUHjR6FbKEIDxqnyTJu9pvyEu0r4mSJx1qUMGnPPegUcIctqan2LI9L2582/pJNgO58mo10XxsNG7Zb2ncuNOjdZ0ja9PPaxla0Ryw+tEdkvfP+EYLu3TgfJM5x7iERxIc9YbrHth0HkLrP8u5Lr/f+UW9taz01FR+qN7LR1nw+/VjkFq8vamk6p/kmQHRRVK5sQkR3Ltmo8Uouk25Rvn9qovF2a0Ms7MT3iMHFtUzTdv0oqwam98Z2dHamxjrRxb+EXU3o0dud/HwCHbZLn5KI5oxHQ9tm1L5GbrpYsMOhHwl7Sfqy8mno7Q+Jvq8oQVq13TR2bZnwy3rBDor+xYztCGh/PB/aH9jp0Pcc9Wxor2LsZGivmNhB0d01XtqGeEnN2KFfcRvqIol87/GumvV4WS0rO8bwMiHQQAMNNNBAAw000EADDTTQQAMNNNBAAw000EADDTTQQAMNNNBAAw000P8V+gtE1BAga7jZmAAAAABJRU5ErkJggg==",
    192: "iVBORw0KGgoAAAANSUhEUgAAAMAAAADACAMAAABlApw1AAAAYFBMVEX////9/v/7/P73+P7y9f3t8fzl6/rb4/nO2ffE0fW5yfOxwvKmuvCes+6RqeyHoep9mel2k+dujeZoieVihORSeOFJcN9Fbd9Aad43YtwsWtsmVdkjU9khUdkfT9gdTthwNN3EAAADh0lEQVR42u3a2ZKjIBQGYNzXGHfFjfd/y0mqptIDInGcQbHq57K7TsIXEc4BCLt5IwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACABgAtktCzHS9I8v7vAqssDn3XtlwviB9Fdw2gjS3y08Jqef+xIn+2Wdr7LCRC89PmdMCQWkIvwm4PoIvFuN/R9bmAzl/3wSm/AsZU3v13i/oTAY0r7UP+BdD6RNGc4jRA6270oVACaoeoW3YSYNj8Ie1UAahtQjQIDgBisrNxgNbZEZGfAajIEcDg74lwWv2A2T8ESPeFhIt2QCF8pRVX/Tj0RaQEdOL8GRf9MNI6FQdWoR0QCKvoZxGtPAUg2YqiAtxfNAM64fuoYnb9AVB7M2oSBLVmQMaPH+6lKzcBuSJq4J9cohnAZ2Ip/89oC6CM4t8qd9IKmPmx0Cln2A9gUkbN/CNotAL4VyAQ/ju5ckCjjBKm2FwroFKNBXGozPJB8hCjSvWH/ldArp60H3JApo7iH2ukFZCpp7ynHJCoB/mkHmH/FfBQd6WQA/j0b53vcO+4fyKgVY/mWT690tWnctOQa+ATMAhw7B0waAgdm4UMeokr9YweGT+N8t8V7lyJDVrIZq4Asei+XMigVEJIFp77slEhmesvTOaEecalqnLfxHSa9UIRPu6qyAwqaIQfk4Sf8VAramKDSspV3eikNf2+K2FOUX9wX0i6rTJdsq3Cap0bW8Fywt5oom9r0W7N3Z1ujNncfQ3oQ+cDtWXK9vrWCY0lntAI47ky5YBj64ysEhZVa+U25YhJfkrZi4mGuyNKtiJec05cLquCRlZabR2zBhW76qTefp3UP3tZniGvTGgWiL33LjjolrfR3lWZfK4avK4pRI+iXZgplz34pLNk7Ga3VUbvy/aJKYD8KS06llhZMBsEyIj/HNZzZPLPacF5gHcZ0HDv3lgKq5Q3mQ14L1RRVrd0nAba5MkquSiY8QBli5Z7A3zKbg3wOnZrgN+zWwPigd0Z4FeMGQ4Yy2gzrw+Kid3h4ivNE29dUwZZy9htbu4ubZkloe85lvO6gRuleT0whrvTAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAwEb7Ba7M/xH8mizfAAAAAElFTkSuQmCC",
    512: "iVBORw0KGgoAAAANSUhEUgAAAgAAAAIACAMAAADDpiTIAAAAYFBMVEX////9/f/5+v719/3s8Pzn7Pvm7Pvf5vnX4PjP2ffF0fW7yvOzw/KrvfGftO6TquyFoOp3lOhsjOZgg+RWe+JNdOBIb99Ca946Zd0zX9wuW9soV9okVNkhUdkeT9gdTtio18MGAAAMpklEQVR42u3dCZqbuBZAYSYbzDzZzNb+d/lcSfqlk65BwIWSzTkLyEfgLyxACEvRobPYBQAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAAIAAYAAQAAgABAACAAEAACwCwBAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAAQAAgABgABAACAAEAAIAABgFwCAAEAAIAAQAAgABAACAAGAAEAAIAAQAAgABAACAAGAAEAAIAAQAAgABAACAAGAAEAAIAAQAAgABAACAAGAAEAAIAAQAAgABAACgGZTU+VJGPieazvuKQiTrLxNpmxbW5d5GoeXt81zbNc7+8HlsYVF1QwAkKjJQ8f6b84lq74ZwXDNk8C2Pu4UZVULgFVHPz19soPd5F0DjvVlp7UbNlapb1s6eXHRAWDZTi7DL3fvOev3B9AWkWvNyA6y6x0AM7sXJ62966b9rgCmKrKt+fl5D4A5VYH2vnXzaTcAbXayFubENQB068JZ+za47gOgTWxrTUEFAK1Kb+aetbNpewBduu7wvxVeAfD15VWyYM9euo0BDJljSRQ1APjiPBss2rHedVMA9dkSysnvAPik29JRllNuB2AQOPv/62zVAuDjvzR38X61i60A1L4lmlsA4KOrvzU/tL8EiAMobEu6ZALAu39q6wZaPwUIA7in1gaFPQDe+f13V+5WuxQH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",
}

# Service worker : rend le site installable. Il ne garde AUCUNE page en cache (données personnelles).
SW = r"""
self.addEventListener('install', function(){ self.skipWaiting(); });
self.addEventListener('activate', function(e){ e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', function(e){
  if(e.request.mode !== 'navigate') return;
  e.respondWith(fetch(e.request).catch(function(){
    return new Response('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><h1>Pas de connexion</h1><p>Vérifie ton internet puis réessaie.</p>',
      {status:503, headers:{'Content-Type':'text/html; charset=utf-8'}});
  }));
});
"""
