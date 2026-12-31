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
.logo::before{content:"";display:inline-block;width:58px;height:58px;margin-right:10px;vertical-align:middle;background:url(/favicon.svg?v=3) center/contain no-repeat}
@media (max-width:520px){header :has(>.logo){flex-wrap:wrap}.logo{flex:1 0 100%}.logo~.account,.logo~a{margin-left:auto}}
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
    // l'encadré reste affiché à chaque visite, tant que l'application n'est pas installée
    var done = function(v){ try{ if(v === undefined) return localStorage.getItem('installee') === '1'; if(v) localStorage.setItem('installee','1'); else localStorage.removeItem('installee'); }catch(e){} return false; };
    var hide = function(){ box.hidden = true; open.hidden = true; };
    var ios = /iphone|ipad|ipod/i.test(navigator.userAgent);
    var reveal = function(){
      box.hidden = false; go.hidden = !prompt; help.hidden = !!prompt;
      help.textContent = ios ? 'Sur iPhone : touche le bouton Partager, puis « Sur l\'écran d\'accueil ».'
        : 'Ouvre le menu de ton navigateur, puis « Ajouter à l\'écran d\'accueil » ou « Installer l\'application ».';
    };
    open.addEventListener('click', function(){ reveal(); box.scrollIntoView({block:'center'}); });
    go.addEventListener('click', function(){
      if(!prompt) return;
      var p = prompt; prompt = null; p.prompt();
      if(p.userChoice) p.userChoice.then(function(c){ if(c.outcome !== 'accepted') reveal(); });
    });
    window.addEventListener('beforeinstallprompt', function(e){ e.preventDefault(); prompt = e; done(false); open.hidden = false; reveal(); });
    window.addEventListener('appinstalled', function(){ done(true); hide(); });
    var start = function(installed){ if(installed || (done() && !prompt)) hide(); else { open.hidden = false; reveal(); } };
    if(navigator.getInstalledRelatedApps) navigator.getInstalledRelatedApps().then(function(l){ start(l.length > 0); }, function(){ start(false); });
    else start(false);
  }
  var first = document.querySelector('[data-autofocus]');
  if(first && window.matchMedia('(min-width:700px)').matches){ first.focus(); }
})();
"""

FAVICON = (
    '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#0b2250"/></linearGradient></defs><rect width="512" height="512" rx="110" fill="url(#g)"/><g stroke="#6ea8ff" stroke-opacity=".3" stroke-width="7" fill="none"><path d="M0 150H60L95 115"/><circle cx="103" cy="107" r="11"/><path d="M512 400H450L420 430V512"/><path d="M0 410H50L85 445"/><circle cx="93" cy="453" r="11"/></g><g transform="translate(77 -22) scale(.7)"><path d="M256 140V100" stroke="#3f9be8" stroke-width="14"/><circle cx="256" cy="94" r="22" fill="#fff" stroke="#3f9be8" stroke-width="13"/><rect x="72" y="238" width="60" height="108" rx="28" fill="#c3d2e4"/><rect x="380" y="238" width="60" height="108" rx="28" fill="#c3d2e4"/><path d="M108 270C108 180 172 132 256 132S404 180 404 270V322C404 392 338 426 256 426S108 392 108 322Z" fill="#fff"/><rect x="138" y="207" width="236" height="140" rx="66" fill="#0f3163"/><g fill="#fff" stroke="#3f9be8" stroke-width="15"><circle cx="200" cy="272" r="22"/><circle cx="312" cy="272" r="22"/></g><path d="M216 374Q256 400 296 374" fill="none" stroke="#0f3163" stroke-width="13" stroke-linecap="round"/></g><rect x="34" y="312" width="444" height="166" rx="36" fill="#fff"/><text x="256" y="394" font-family="Arial,Helvetica,sans-serif" font-weight="800" text-anchor="middle" font-size="84" fill="#0f3163">go · went</text><text x="256" y="456" font-family="Arial,Helvetica,sans-serif" font-weight="800" text-anchor="middle" font-size="60" fill="#2563eb">gone</text></svg>'''
)
# Icônes de l'application (PNG en base64 : toujours aucune ressource externe)
ICONS = {
    180: "iVBORw0KGgoAAAANSUhEUgAAALQAAAC0CAIAAACyr5FlAAAQAElEQVR4Aez9B7xdZbH/j89z0nslPYSqqHRBJagoCCoiTVRQLKjYFUGvXvVartcKCgpirygoHRQFK9JEpKMI0oRQExIgvWf+78/Ms/bep4WgwP3f39fz2nvWrJn3fGaeZ62zzz47CXRt8aZ5W7553hZvmhv2gS3fNHeLw7APbHHY/Vsedv8Wh9235WH3bfHGe7c47N4t3ngPdvM33I0T9u7N3zBnizfM2fwNd23xhrs2f/2dm7/hzs1f/w8em73ujs1ff8fmr7sdu9nrbsPZ7FDsbZsdeuvmh9662aG3bH7oLZu99u+bHfr3zV57M3bT19y02WtvauyNm73mb5segr1x00P+uulr/rrpIX/hscnBN2x6yA2bHHx92Os2Pfj6TV6NvW6TV18bj2s2ffU1m7zq6k1effUmr7qKx6xXXrnJq66c9co/h71ik1f+edZB2CtmHfSneFw+66DLN37FH2cd9MeNX3GZ7IGXznrFZRvLXrrxgZfMOvCSjQ+8eNaBF298wEUbH3jRxgf8gcfM/S/c+IALZ+7/+7C/23j/38/cD/u7mfv9Nh6/mbnfb2bs++uZ+/16xr6/kn35BTP3vWBGtb+c8fLzZ+yD/eWMfX4x4+W/mLHPeTymv+znM/b5+fSX/SzsuTNe9rPpe2PPnb73OfE4e/reZ0976VnT9z5r2kvPnP7SM6e95IzpLz1j2ktOD3sazrQXnzb9JadNffGp0/T46bQX/3TqXj+Z9uKfTN3rFNk9T5621ylTZU+euueP4/GjqXv+aMqLTpq650lTXvTDqS/64ZQ9fjD1RT+Yssf3w34PZ8ru2O91lWLmjknr5kTc3QhbY0lHREzBdGMiKZIEVdShUH33zBLpqQnqtSqyFlYRZrDoAlJ1zDOLGhEsahkRY1HVqEXEMpskkW6awbfmhJFmdMyqykN002zPQHcxZKMKHzYtamSrVbZOklmLhHxq45AdI9ysQlXyq6Z7ZrGqiCw+XXTKWppI5c27aUaWvm2esg7N1s60Nd3h2ZMu1ZQiAu0alDpn0BBIybYZZalSljngUssckni1bd5as8KqCh6oO99m3CoThwAdi3LpR5NsTMixkvKcObWulAnrKZ3Zatua8Mi4yJiNE/hmZzz5nEGMW+HgTpx1YZlQ1qSAH0mHSd8q6EYiToiLd5iOOcm6E29rcnXNIxxx99LMbBF4tDnhEasoyurboYkyCqkZvjGhGLOuYqrEsguFGpdK5ojAUQmCFeN0Ku2sSsWTFWNkFYIkgkWhrWkiibQ1zTJbWC3KlMI0M6Bg+nKTkIdpbMNIDcYd0+JLZJMnLiYi+J0MPkxarShmgBGvQ9UUY74+TQvSxFQ1s8p3aiK0/jnJtua00HSPorDmqWnskkfW3CJNJPuSSSbCTrxzXWSJVNJdjHnyxEWK8NQky1lX7oXXoGdUllAUWWuFMJp+nbLo1qwOegavHvDmETFIIlg6yQbDfAYjn6THfNJkksrEIRRSx8WbE6YoePltTRLmnbwYC8Ytkk4WHkvLausMOQ5JzcCh8nGoJFH3Ar9hmtok8SivQ4HqEPMchUhrhm6aQO5k4bFiEIqO+JFkBmV4WoDE5cdJ+lhpusMTLhy8zgBJlhnY5/SVhAyICDxWDIc40SsHNEBG8UnJRik+S8xsWjO9Bhor8DogPmdkRXLimgw1IlgFopM0dVKrImuFHXdFMps8OoCPWdNQo7R2N+rpy/6Gvs4ImZdYFwYUn45prf91iaE+dPCtt2ZkOzStNOsiYzyjlo74nJVQgJca52Qjktm0mcXqNLL4yVNhcYKRL0LrIksES7ZtOTHtMN0zK0ukh2bMkExLk/ccUe1SJ0olRLRzY4WoEI0s/ZQ1l3WyUK4nfjAdPC4yQbZ4UOvGt/aI8GPVDDGp0Rmf2XCwJWYONQvreWgYTWXBZKQ0e0Q5EdJGhIE4b9ZVgg81KxwiTh6ejrKmlVbfHQYf0JwkoNu/pMk3Dpr6ntxgTfjoq/6OYZ6cAQV8LCstsS6ympOQB6kTkvK7CnNnNC25hgMJl05PwPsMDa8JWLrmju501KxGR6Vrd7mKsCqy4nVQbSePQPKWrwHNujoZ/GSqZXcoQ9861NzJEsudwW/3rZpGlicWpmqa4VfSpaY5o9j48n403a2HpgcZFoXQpJ4mbs26ODG+gskZ6ButYEi6NesiC0iIbNpG04lThRVD2hXBx5WNqXjliGksbBLYRj1cZCPbYiQgraoeEF3pJBdt787XRN5hKtKaG7UQc4tDgF4tMwTjbuI5kIgIA1kvXkyTjaQLN1m1jKkMTdds7rjIyCdT+ThQ1eILvAUDHwkMPLbFIIQfm4mrDE+kq12/JllGCRSDjiFknn4kvXCICJq4YkhHJH1sYU53soQLB5dCe84+NAU1Mgh356l0L6V0QdTrKmGFiYAXFEXgqhJGei6fkBijvoOXqwizkoVv2cp7Zi2Vaza64FcmNFGgFxGs/BZj6k6kg69qSRJX3+48c9Ex1WQjSyR1xEO4lMmiwFlm25pkoyqzaTNbrbJ1ksxaJORTG4dH13SPIllVSFN+zslUaOLDyBfh3TSDT0bJ2CtWBJ9VWmkwGRHjDp9MWxPPPRluDnkQDa2fbfhSbLTgk5ZWdCWbjHHP1gguMqFmYd1hqMW2+NZ6zA1NCvIAIx/avfSjWZkow+/Q1MwZDlulOxlra6JPKxfJEAEZKw2/b01Qd0Cmw1bGpIAfSS8ouONbBR3NbjzZmCEZeIZArc2gYFJAU/GGD19GfDCcJIMtbU0vSLuT7VOTJAqlzRsTomCiVdXyIfGx3ByW9xSVcFiiyqESnZSlPnyyYqzOAUkEC1OYOxh8GFkl1JXTzJbQVNi8NRkKAHQggq+se7XdNcmKdJc1L5FNkkh2ZHL8SgaDD5NW2ZgBRrwOoeYuJngYfKyS5kyVviYkZE7fqmaGT7Z0akax8eWOoar0mJN4RDIr6x5FYUMfTeJpUbBIE8m+RPrSzJ/aUNE3NJNnpckr58oSSU2EpUai6UtEREzYRX2k3ForlEv4UX7vF29OLe2k6Fpb7eSKIyFGPsv0mE+aTAYfWVXrKYaAizcnSyB4+W1NEuadvBgLxi2SThYeS8tqu6/LXDPAVD4OlSTqXuA3TDM2EN7c62cJIeY5Sr+aQO5k6YZ1fISiI34kpZlZC5A4ZEbSx2pOd3iYwqGZAZIsM7DP6SsJGRAReKwYDnGSPrawdkiC2GJdqLA44yvOgyDAUHqtjjA+g4U1L9EKA4Tt4K1OwzHKMGJYuVuJrkQq445PVtYeo6ahRqlnd2M0c1MXx9eZDl4ijQHF75iz33WJoT5mw+9DM7IdmlaadZGhrarigCFSYir4jMtGJLNpM4vVaWTxRercLU4wqClgWhdZIliybcuJuRj3zMoS6aHpHqCYtiaeK9KomcW64pUDD5UkGi3OUGdnLQ7GuXu1bd5a6ycfoBj8SuK5txm3ysShk7F+NGE0Qxwwmp5zaeoap0zYKt0wgjo0O2aIlZI2Vhp+aBKA6dBE1B01VoCtjHmEFSfSuS4YJP41Tb5xvMQ+0MXUhOa+Xk34YKI9hqmSRwEfy1SpSVaahGJdNCMCI2seYdngq2YXOZ3r1KXSq5KsGOpDAEMEi3phfzt500rIBm+ZFdliGr5h6KjGyVTbMOhLJ2o7eQJJWvN7f66wk8FPplp2nDJaMaFxcEwynKxvzuStY06r6zIqW5rRhki/mpDNuqhrk+4qDX2vQ3HQPWpK4IOL4dBzTgqadZHtR1MKdX/M25rWS5P6ZsIWr885iEcjltbU1JAOepKOgzGNeXWZyLvzNZHvjNRC67FgknQ31mweYGNDk7CSzXxoE2Gg3nwfmsj11nT1dTfxLn+9mroe0dHCuiT71qzrQk2MB4mNMiJKk3MvzbqQKWQ9SE4iS5u8++EjCa9qnqw6I/JbfFQVNN3JEi4c/FE1BUknQHrJpzjU8ImUqqlxCnhkmYFs/YSUKBznIADpJ4EO2eq7JiNLBJt8y7YZXWPrxihSB4RPTRToRRVWfouJ+YiI9KiyqpakUQ/TnSdGx1STjSyR1GFdqkq1tOaZbWsSjypI1NJmtlpl6ySZtUjIpzYOj67pHkWyqpCm/JxTfZuIfBHeTTOy9G3zMB2aWmkw2YUkuwGPJdLWxGuqyDrbHFXizYnA65Wj1RueenXlAMG5isCg9b1FJYEePGnisFjV4nl7PciEGArK80wesnDPkhZvJSYTGRExOnF4yLQl+AyHdYtDZqsNJv3Sl6b2Th29YbSulIFXXxIxQ+1rTha/2pamBCTUe4YSM8CbW+HgLklOhLuhYFVTcfcSfPgymiEYTuibNhnEyBYO7sTRw4oJPsKODaa9LnUMvtvamxkaHrHQTANfjFeO/ClgnZWom74856j1lJsimiZ8EFWRRosTM3iyhdW6K2xuzO1ufKWNCPrKejDYhpFai/SoMi+RTV5J896aMKmZlhksZqi8Do7JLLPDw/StiX6gMMlTiS++UzOKAyTPsdeczB+Tk6OjrHsUhTVPTeIoY8VEWn6QRJKJsLqIbGYg2yaDZ/eSJy5ShFsUYzirNqbCd7jwrVNTCQ/jvHI8yu/9qjTpuFvWYGsnQjTAVnVG8phPmpq1ZnXQE5JKLLw5OuFyCeSTIcKJ2ph38tK0YDyTThYeS8tq0USOqBu8uWbgrH/N9vdWZRAyx/TQjA10NN3/v/l5BnvFqtkrrLOHLNicPeG3Fe1RjcYBA8demItISw0RLFmuesuSxcdGlqvyWF6H0GcOj+thbYuaNA01XM3Q7tvwTGj6cvoCsRLZyBIJvt91kYXHIiAbVfhtTTx3mEaTSeq6yECqKg4YItkRPuOy69GkJrItHgWLE4x8APNumsHDSJmDaa80G3TMqSsSDArBKBGgE+FEkiafLBEsWUem+Y6qjHcw5twcOqcTdBKqxHM3Ks3RDRckSAtLiIRlttrWeggzAQUWB8BH1YQRHwdM8BgvMUPKhPX1asIj4yIZIoTgtXe5orDdNEF7r8WkQPsQ8NLsuzkBSfxrmoyDZuFAc9sgTfjoq/4q0GxMZY4CPpZll9irihCKddGFCIxsT77RlCQCnuuKUilzc0RUpY4BL5HEkMCiTqSlDkMEFbL4PDIrsjUNc4ffMA6Dn0y1DSM1VHrxBJK0f3+ewVVnO4yvuEbu7EzdT653ayc9suYdVydIc/afK0iVo9EPr6y7bMPnJ6RUqIp6PLoa01hGTHTU6L4h7YpXRr6K1NukSxweqzITqTSVkKFJNlwQZckQ4aQ334cm3Xtruvq6m3iXv17N9vdr7duvpgZHE7VAvNoow1eaHB2bdTGaeA+Sk8gaV6LxKaVKTERYdUZQg8WSTVvQ9FiLWwmIeJvpQ1OQGA/jcYguvTT1zSjNyDIDBWJCUyquvkRKib/PkQS9SyShiYTrROCISBKiQ1EMim7dGEUcnqysVQXUiGBRcHhcZgAAEABJREFUa/HS4+mdfFVLEgX1bWlakCbNVJONbEtTfE9N8erbxPEtqtAnljY7VqustTTFREJkThszoBNhTYVvqpIvHtQ9s1jOMosvUufeilS+h2aqpU0e26GplUa2renS1J5AmstYewb1FW/Z1/Tl+MmTlY4pgk8Sy48VT69a7lkI5nXL3aGGM1l6A9Ws41LfZtwqEweydMUGo+/X8K3Nh46YhocMxkvMkOGwVTqz1QaTftGaXWSHpvaOuWNmlEvwYhDjEHHyqSBrUhBJ1L20NJ2kQkaV6QSGELasXxMFc4og4Vlp8uHLEEGz/zm9RHGiWOl0aJJEoXTMIDWPCS1s40NSiw0+1iI5ngRcVeZkOxidkebmwHrRqWPAsUxMBFo582qVkM9pZguTuarg1cMjm5aq4MME415Ym4sRj0r4dMRl5MwmT0RMw3cy+DBpNWHMUHkdpJ/ZR9FkQnjTVMlTWWfo1KTZ+uck25rT0KCtR1FY89SklablYM5e0TFch6QgGfxkZJsZyLZJF8/OJE9cpIiqiQJn1cZU+A4XvnVqKhFq/WgyIZ9zqFY9qGRutN2iUJWc4cOhLwvjThA+5tNnCZqVNPFAw4UBd4M36SgZ8wmJCGnTiXfy0qzZTCpLu07G0ESOqONy0AwcQoyQWD0r4wV+wzRjQHhG+3/r8wxdTXbQWTu76OyeYYo+IVWYGFuCFRebZISF8ATkpNqiLFel/t7PnSHSaxYfFCbV0j6KpqEG6NndqKenuoQmPiHzbpqRJYKy5e8yVPWagWxbk2xUmb6qcmaxtA81JqnrQg8QBSxZ2ZiBCDyWiOx6NCEi2+KlGScY+QA9NIO3tBws5nSHp5cskcjK95oNUExbE88VoYqsA/IdogMtOVE6FWQbTeWSwSqhT0jdqIRQCS5bIV3OADihBh+rTnjusY8eWQuLgvJ6ulfbjybZXpoIewk+1KpmHuBJVxtM+qXZIyYiIk0idRV1hhJ81eQQsyVfNc0j3OKRUcQUAHRm6Lz7qXosmpR6J78Bc8JH30AxdMwZck4sI6YmWc1JKNZFMyLiETCPsGzwhJyspYGPverO6KwycoV24aiecvNCDZXhw6kf6YhwmtkIqDKzOQ0KANTB4CdTbXdNsiKrZnZk+YTRjPetDU9IZEyFX9Xo4VTV72/NAOTUKgHDgRmYCh+rpDkN0idLBAtTNc3wM1tt8GSNL3d0kieLj41wL80kwzJVaAIi45avbVFsfAXTj2ZdF1lAiilK22iiRkBWDGmvPi6R6KuZFW12Mmcma0Ae2bTmydOrMu7JEIHf8H8rq3JpoUipO40YU1rmEWhs8/3qbuI5mA0eNGD48MHDhw8aMmwQwU6eU608QlUTv7emq6M3miJNkT5nKM0MBo8aZVhOWHH4uRhsbmBBbkAZNHrY4NHDysA+PvsR2akJHzroIUzWEGr0I+mFQ0SYEFcMaETSxxY03ckSLhzchXCCLn4fmoLEBIiC/BYfVaVqsqlWwCPLDJDiQ5MwfrWCUs6MLH3RiSq9cojrHpWwgWSNU05JWEWUbfjsCppZ+hHBdmqOGTts3IQRo0YPHTV62NixwyZsNGrgoAEtHlKtmKaliU/I1DfVZCObVSQ1A10ZSyeairPMFryISzmqQIilzWy1yhpVY7aYvNlLt9/4BVvNfMFWm+29/finT099qsiikzwK+Kaq2pGIZoNzh9FpZPFF6tyTJwKlQKyLLBFsZqtV2sNIjawY88zKd88skezb1sTzWkXWAWMS8aGQfA9NskSwZKnC0gUlWdd7DmutvxUVjSLnakKJtxm3rMyDyDYTPxdUZS1+3LhhQ4cOIiYyNLu6bPyEkV1dhS+uQahZ2CoNmRPL8n0QVfglVisyIoxFGQqdfAleDGIcYrbsjoJI8wg3ttiEradPeNrU/DgQgMe4LadM2Wnzyrs/iiZTNZrUMlXy4csQWe+c6DOgJ4pV3w5NpkUhNcM3qbn4bmtvZgimQ1MgAq6qngysG18YuRysrVnitxVNw3jE0zacmRWmdDrpZ6HCMBExvlxaqlDCwzS2YQYPHTh4iO6M5UtXzZ+3aN4Dix55eGm089Fjh4eDolvDswiE0aQvPpppRXLVo2NOT1ykq2PyMPBY4mJamnQgZN7SdDN8yFLK0Emjxmy6kZm9ZaeRpx680TmHbnTE7FGDB9jIaeNGb7KRGNSdChq69dB0z46yoQ+PVFrq4CkjgoUhUkIBPxnZZl1k22Qq99LMdbXVoqCtyWnoW6dmNAsT0/bSRM0iTTUzhBtkvHLIy6g4EGcXdDcQZProrc8SmIxKMXEI0KtlGrqqwIKvmsPiNWP16rWLFi1bu3YdXytXrF60cDnM4MEDeO0wtxBzdKjG0rFaNJmEqBu8uWbgrPJxqCRR9wJvnuGwTpYMtodmbKAXHdaNmjYO4OVbDTt0+xGTR3aNHdp1wNOHv2qbEQS5P0qnJqLeXROF6Ih+JKWZHS1A4uhkJH2sNN3hYQoHr5+pQJK10ExfSciAiMBjxXCIk/SxhTkhCWJV1oemwmSZBlt0VmXo6BqX60sk1CQEoU9Ia5RIJDHmTrm7lehKpDKEdOIYuhQE3DHiOcfv3mnAQCVXr1oTPGqAvnb1Wg+BAQO7rOGpDsa7aUaWCBNbvueHy+K0Jp4sbbCW2ajC5yxtZrG0DzUrzboGjRoKs8WEQdjW4ykTdTpo1LAN0qQsOqKfvPrGCUY+QI85g7e0HCy2wx0eBVkikZXvNRugmLYmnitCFVl3s2ZdZKJtzUqn0SQuPg6mhBh43LRk8enalefsGjA+llza0swXsiRdWpzI9WSMaWoEF5naiSwna9dwC/uAAfk5LMJeSukaYPSmaO26tTD1pG9NeBAXTwGi7vCddyqiaBIRQ5IDDGTwZHEzW3330rGudat14y5ZxZyA9bFkpU7XrlqDGDLwDBE5x1Ydc7LhI+8l9oGICdFi1jsnfDDIRYF0mMocBXwsHVOzIoRc0jQjAiPbk280BSLgOUOUSpkQmkDUmhtZIqZzTnDDmkj0GYebw9QvBOB4FMJeCU4zC42PgKw5DH4UebVRRVa8Duq0auUaXh6GDB0wbPggdw3Dc+To4TBr+SmjW4fRHJxDX5r5083gxSDBwdUxeabK7gpDNTOQJYJta5rhwxtRV0dpFlv58DIiF9yyfMkqBfFXrPHz/r4cZ9Ujy8T30PToHhaF0IRlMyiP9+MxUIZw6RaMqqTGuTujpM9Zm/RgzJMn3mYQcicCjysbU+ErGj7ZHryy7rK9Nd1NCadKahw8yLTmZN2ti2WRkuXeJ4BHin4mmjNEsNCoQOYEsvDBUNRaD0w3vtjwYYOHDhs8eszwSVNGj5s4ctKkMQN5s2G2aOFS1OCxUsMLIXwUwqVtzBBdOOk9Q2lmMGYOIQxKWHSqhXF0FChIg0YCg+Yjtz2wZvmquxeufe1pD37h4kXHXbbotafN/9u81evWrFtw0z3i3UVGVUjgKYKPmCwHYkBOFySV7TFDqTMoXOC9OxO7HQJVoRRBRBrh7jwy7qVqcotaAW9QqpjKQpMwfrWCQgdD1jlQExafiHklQwJcrxwsiFMs58LgODCBuXqET1aMeTCOChGseje8Kng2/PARQ0aNHrp06QreeHYVK6UMGsRPFCp84cNLeVGBbWmmmmyolbBktXS4RpMIZ5kteBFH0RqeWGXwXHOSDd7CemYtivH5sXLfFbeuXLR84Qo//5bl5960fMGydauWrrz3spvXrlhJLQxKsi01nRgKZEOmrZmRynfsFfHkqzW+oqpDUyuNVbQ13eG1J+DmMtasiB6RxcBIX2nHT56IdEwRfJJpybYYNGCIYMnKwsUMHIlwc3h6aXMH4UKWcpcWJ5EO44V7NiJMVkJLfETolDx3xshRQ+BXr1o75875Dy1YsnzpyhXLVy1ZuGz+3IXLV6xCmiwTVNvWRB8Z76GpvaOGlmFL8GIYkEPEyVQ1eVJAP5JeWnM6CGnPOTnhx8fdf/jrvL/c5RF+6OZ75/zmhlUPL2YIssSw6MAzQ6oRIVtihvBliCTDiXgqnb76WUMV2cLBaaK8nvhMZR5h2WBavEkNBh1TVdU0kfhUBU9aWUsD35cmkPEFQxmMzjlBwNXFumlaDArOzYHVqfqxWg/OosZdubQRQSzEg3FHhCoYdg1LNi13xqjRQ8iuXbPu4QVL1qxZu3Llan6bXfjIsqVLV65z8FA2KVCFZlqpxQzoAGGJpxUTPAw+lrgY9gJBTqynJufMAFk6NaM4cPIcY4Z1vnzuQjKl2PIHF5kxY81CMAMp6Rg9xOMTT6tYpIkkSQQdshGWDj5bLBtQGCebPKtInngyRIy0B2ONjZUqDBe+NeuioykhEgW5VCVDzjUDvZKhmpgY78aTpVZZD970CSkeQY/59FkCk1FZtYwsbmOZxpws5cHLz05AqONzZ+RrxlrujIeWrFm7Ft48k67enMAhkRbN6hua5pqBTFS5xYEqRkxb4C361qQTh8e2GINxGAJetEfryMKEmFscpm80bIenjDlkr40//fatT/3MLj/5+E5fftl4Hid/ePtTPzv7c+/e7tCXztr56eNnTh4Gn3uCHKWyHMylmcbjEBGyxLGlzkBbK/BeZ8isMVXDK+nMqSPZCBsK8uMkfWypmowDj3IfmlJBjSS26Ew6DEhH54BiWJcCQiLwgbCckJfP07ood7cSXQlAyxKKA4YuhRp3DCNjY0pcJ1v5qugjRup9BrzujHjNqEwzGWpEsDBIoCYbWSIo2xPyeYbRkef40YMO22fWqZ9+9t0/f9mfvrf7z7703KPfs+0bXrbJrttNfM7Tx20/dRCPZ201dtdtJ77upZt8/t3bn33M8y//3ovv+cUBZx39/MP332LyhKFMyMxY1KQZJxj5CnmugoiYWJel5dDsUmZliURWvms/2Y0AnUhbE88VaTTNmutFxvhqslTpioRmhPvQhKEKi5osXA8+pmISfQLRWk8GiRpFnKDhUkfFmKZGcEE0K3mUOZE1HzlqKDcHQd0ZDy3t+ZqxPk1vzxBdpMnE4as7og5TWHnKwItR42ZCGHOyHTyIIua22fQRR7976+t+/KJPve0Zs7edoLrH8nz21hM/8dZtr/nxy77ygWc9bdPRdEFTAu5WcB2/o29rTu9jzuBRgMcyYmn2FiHUiEhNJ7ihbA7ZwbNUxS1NM0N3RmfoiJErlN0jgo6stTQJOzMgStwERt/CKwcx1LGEmTt8kqYvakh4iDe2YZAMpIrFnTG4FFu7xvN9huVrQMOvV/MJ/Dxjmy1Gf/PDO1x44vMP2Wum/ctfB+2x8W++ttf3P7nrzltPrCty7YyZs3b2PfeKPvjGVffYHwvrTpYqLLuXfCU5wCgRpAWJjd1TGCB8jlLmYG5KiCQi17ynpldGOFkO7iLTmrLuRBmKgzKdmvr7HMRIplWOGtYaRXQ1VmipiAuICnKKcGJRxp0xfMRgovJ3nucAABAASURBVGvX+sPt9xkNQ8JUJbVURtOVdbdcj2RMkZYmRS2+wNesiaSMtDmmxRiMo6BACWjYkAEfet2W5xy9y96zp3TVd95UPA6PPZ899exjXviF9z5z1PCByKllrKvUGThhHKwm5FAZrm4zMwNSBZ/ZCLP07jw5VlQ1uZ1Cs0E7Nataw3MkK5COLk0VE8UnYuySelHFocQh+CBhIIPRnqmSmohCiyMXkShstCKSWSxrw8JzZ/DThB66MxYsXrNmLfFumqaudISBr5qhRiR1xEP0M0NlyEYV+rBpUSNbrbLaQSLP2GzUL47d5d2v3HzQQJLBPq6GyQ/de/MLv/WSXbefhE9H2mBNM3i16uhhmj3U3J7ZypOOddWdae0VpNeq4C2sm74cP3k6Soeq7BtVgbQZYjDdeUOBWiPnjuVIpDIWfc35hFRBonkQFzSVhXvWVEmgRG/1iEiL587o9pqxpvvvJipIhca2Nb1Pzc67pDVDysCrb4yIIStrTha/2mJ0eM8rN/v5F3fdcuZIgCf0MXXi8FM/98JPvnWHQQM7XoMLW631cqA7sxm71zEnqyhMGREDJMsWi+aEZFhrr4tQaWkqScD71JSGWhpZINO5y6JPl+6aFqJkTQi4W3ema8RI/e29ESMGjxg+SHbEICL4I0coPnLEEK79yJGyI7AjB2OFjRyCHT1m2IiR+T5j3cO8Zqzu9ZrBTNE8xtBqGSGWyRyP//uMwo67v3DHjY56zRZP0AuGVtP9WYodfuBTD37xZoTjPqjr0nWJEOutqzYHFkMudkbfCaTdMcSq5QpFxCkP32JdnMEYUGbT9tKkVzLJBy59+so3J4uvrLtsRKhS1oOMCEzXyJGD+Vhi5ChZrvTIUUNGjBwycvTQEaOGjIrfPkYpMngUwZFDRo0cOnLkkJGjhoJhhw7TH22vzc8zerxmqK160wNXtlmhu7FH5k/I5xlbzRr5jQ9tP3CAflzS90l7fO7dO71wp6m5rmjq2Fg1O139uvsBkSWBFcMhTtLHltgrbgxzLyp7Yj/PoCMjcKeqFR114qXUvxyn6bkrYw6DYFQsNUSwgnlCkJCTvJFdl+9A1/R6zWhIGK2QKrqy3MZa/i6DpodaWtNe0DG7W2ajCp+ztJnFSllZJtH365QJQ076xE5DhwwI7Ek1XV3l6x/ZdbPp/CBjrroiee6y5qY5w3fXZFglFOm9LnYgeLO4S0xftSqKVMW1tNAkKT4ORLQn+CYG5Q7eyCaZliyR5FETaU4ks9iuuQ8smvvA4gfub+zcxQ88sHDuA4uIzJuLXTjvAVJEFs69/5G5pLD3L3zgvkc4xT44b9GaNf9r7zOM9blz/7ES1vbptz1j6kT95R3iT/5j9IjBXzji2UxEa+bRLpszFT5W14ArbU5WhpDL56oQgZG1HjxiYiwNPHeD9WAkRK3ByOWAGxYeAWvxtPJSBFWeLEz/mvnyS41A1blXS41HD5NlbaEYvjktSCZp+RrQ8JUMBj+ZatkdymhloRN+MsRC05M0zmFamviEzGGSpx6/7mno7PXsSS9+zmRR/3vP2dtNftVem+WEabkgPebUymKRMabjEkkGn3XprooV5erIEqlqLr4PTfdk2poeZFpT1l3J0Iw+Mr0ZQcHQtv7ZCq3duHKWNG5EQg0RTiwOBLISq/UETzaSThZJLNlq0fRumiKbqr40i1au4kyuR1NNmCE7dhX/wGu3pO5//fGRN+0wZLB+c2ESRmS9sho01pLG42CyZCtZ94oNMOGRZW8za3yfWO5kYwVJwTBkQ1PF7Ag+EWvIkBBuoEpHQD58nTBCpVCmuMDCJ6Q6lQpzVC4ipi9xOT1ZBcyiXHzGUbfuPM1h4FGTjSyRNg/B9KYDhkNm4StDNqoymzaz1SprWZXZV+w+fatNRoXft7n+5jnf+unv3/+5kw858oSXveXof+Jx8PtOOOqzP/76Kb+99m939t0jopPGD3vLgU/TnGyw5mzvFbthSijCqgOXz6oj7GRZeljPLD5VmZVtNMlShSXbYtCEIYIlKwsRM3AkgoVp8Vy7YJxIZmUVUgSd/LMVfb9SyWS54wBSqSEd9CRN1L1wj5uLCRFUUCfTyVgwGSkxn3hzIskzGb6mobKHJqgHGXxlTB3xI+ltzQDfsu8mqPV+rFvnp59/xY77fWS313zqg0ef8t3TLzz/ousvu+aWf+JxwcXXf++MP3z4iz994aGf3urF7//OaReuir9/2rvpoXtvmXOy0hL7wMzGnLEP8N3Wbk62g9d2wBi8XDeqrAejisrIdfy2Zi/eiiAYE8hQbr2YUlpMZGP/uxTzpjc17qhkJ2TwqzWnPNeAJS6m4TsZfDTTimR3+tIUs35N0yTsD32rmhk+mqVTs9jTNxn19E1HW6+vRUuWH/DOYw//6LfvuHter+S/FHjgwYUf+PzJe77xcwseXtxbaNbUUbO3n8KcpKplLSzYHaMVkTAvsXtEtM7wWV7yMKaEhwnb8JRWxj0ZIvBt0itPtk0KqnybNEWSScs+W4wFg6Z+OuI5WMyHT1RWISRdT3yi7io0j6yFVZZMJ2OtK+e4JJ+QzzPoiHTOsMu24+O0m5lz3/w9Xv+Zi/58U7fo43LSiFx/0127v/4zN99xXxNoH18ye2YpTOcKpfE4mGxeCWyJvWLjuSpF+P/O5xl0r3MyimsGfecb7znYY3cmY1aIjKatNaZrTLYEaVhWKBWtU2eETArwMLKRbTRbP7OC97DBd9MkHlUSs4ZB3b1Dk0n0eUaLQQF/l617/hH86tVr3vzhb9165wNkn9DHXffOP/wj3+YlqkeX2dvVVw52w1hArqLXujS/Vm0Wd4npK9YePFmVUiVGcSKBuCkRO2NtS1ZhiB68tXmubDCKwMPKKqQI05aQLpHgPYflVdQ5KhHFcF2wqqSCWZneYo4QIWYq8IYh4BZMRvrQZGLzzKYtwadM4eDKdvSFVseYQfow+IAktpo14kU7jz9oj8l7PmfCLtv0vDmO+MyPrvzLHXR5Eh5/ueXuN37oG+vW6Ruu1e4Zm49/+QtnvfLFm7/k+TO33mIcca6KbKwRn1U0a3HWxfLIsi4scYu96s7ojKwYudordIiI1655hLGEvRSdkRVPlr7r03R1hIGMAmkWXjmo6Yg2U7rpix4KqI+YeA1oeCUaBj+Zarnq4ukTOuEnQ3fGpneSCLCU1mRkiWBhkqceH5542gED7PADpn/irZu/ef8Zr9hjyuH7zxw9Qn9uDpCPeQsWnnnBFem3LCvZaLtdN97joM32eeOMFx4wZvOtW6lHdUbNeuqM3fbbbJ83zNrzVZOe+QLr6taO8j9c8bc59y3A6Xy841XPeNVLNn/zgU/7xLt2ft/rtx0yiI+UmIJludYO2uxkrotVsw+klfVkvMfaySZDNTwkESwKsuy3NJUkYoGGcWUbTSKRpZTdRcYt2sBwIptk/ltZ05fqwS2SBFr1KrSajaSTRQXbYizuBrLuuMgE31QZCfNOvsBbMJ5JJ9uPppqURgHpN+wzbfed2y8Vw/XPcaO6Md869cKVq/Tv2JqADRg6Ysv9D5++697jn7rD6I23nPi0nTZ98SHcIh66LaxPZ+rsl2z+stdPfMazRm/8lHFbbjft2Xs+5aB3DBo5thNet86P/d4vOyP4Qwe3P8Xfdcep7zhkG4IsprB2dy6iuZWOdWXWIkFYJDsCKcjJwivr8vUdFVlFDDU2RpaDcBODTxU6sqYsPsrES6FNMiaFfjS5nY0uegZBJT6PKK+KnGoaCYaiVQsD3/TDdSJMUHl0u2nWLHxlyPbWjKpkQs3C1o5bbTLiRc9q3xk0GjKofQ045XHOb67Edj5m7LbvyKmzOiP43CKTt38uznoe47facfL2z+sBDJ84ZdZer+4R/PWlN+SiWvHB3Qd77o5Td9p6Uq7LtGoLW9eFz/ZlVpYdFqNslY29SoYdgkmfLL64HnwoVMY8GKcLvFHfqBFJhhhM+jD4XHFuDocmKs7kkyOCLdzjJl3zTNZDZqsNJv0S86FLJyKpSQ981NKW4MUgxoEpSdCAmvDhI6y+VJWWpot7yqzhOnQ8B3b/A9hHFi+77a65HXkbMXXTcfFD5KkTB5647/hzXzfp3c8ZNXYoC7cpO+/RNaSnYKu2DBw0bde9OR05uHzshWPOe/2kT+4x9ikT9TNl5JSNx4Ym2Xw8MH/hnPu7/WQZ0KUWmU279RYTtCJO3FmX9kc+T1xnizvXTqgU7USkjSwRY5dae8XOmItATQkUdIZrHsadqv41IwvTv2YsIIjsDclIuQYsTVBXj14MPLOkFclVD0a8yhyT2UfRzKWY0zd5KvHRLJ2aNHOfNXWYZDueXfqkpn0+57757ZPwRs7YNI726T3HPWPSoDFDykFbD3/VNronugYOGj55RmZ726HjJw8conaH7zxqj82Hcou8YNMhH95tTJIjplXZPMXO6f62Y+AAJibcfkybPKLuZLMudoZIXbU7Bexe4ao7e0BYlkMyIRSMd1hzsuyVsu6yEaFKah5kRJJJS9aiDQwzyCaZtuG7gkNTulmJVaFJ19yyEgIVLNlqmxU6DJCvw8DIKiRKT3yi7gXePLKPohmb40WH/BXAo4o2ti5+C0e29VCqdWLW4wqRGTJan4IMGWATR8R3AiGznWfoX+PhDh2jLE7vx+DR+i2D+Mwx7Z9cm44bOH6YdIaM6fbTDWxOz/uyx2g2aIB2m3VZXYVTpf1kpbEz+NTIBkTWQMg6B9yw7iR1D+WuAkWEM1wgLAqy5lVNJ16KhHANGbnaW3SIiCdi3oPXOs3BYSzKK8G5Kqmp2WQcBh4V2cgSkXr+2SwzJp+Wfsk0cZERQZ9YWtSIYxtNJilEMoutftUk0O9j6GD9/aPO9MpFD3G6cq1de98qnHxcfe/KdDKbfg+7aqEKCV4+p8L4dz6y5qHl2tZVi2uW4AY+tIN8h9RV6EzrZRfcWXvnbrfXq4SyULhpyeKrvtlJIjGDmxLiUZNrimRWViFFoq9OeIaPqVUoiKQTv61g0Y1zjBemN48aMJKhZd4wUrFgMlJiPvHBkDYi4SPXMCVnJQwvhgQnkg9lU8cOHkQRU1JQS7NGVN73c8wo/bzozC25p37gcfwfF//q1hUPL1936l+W8YBZu3rVsrn34vT5WPHwvDXL9Z8C+OXfl5907dIFy9ZdeMeKz1+0KOHFd1fZPMX2bk2w86Fd8lhSGvzYK+KsHcuyS+GYaWPVRIwNiGXDpC/C2R821UvRGfFAwJ0qEoqKobiTiaw7PIwsfv8zxCuHUY8uslgqdS05yWkIoUKTGMNbXckW7hLUyRlVHKqF4aTQ1SuPgqaJCD7ZtDDow1OJjybxatFUggy4dDgwFcB6HmNGDeuRXXr/nQ/+5XKCfNN/7qKFB5z84NevWMwtQmTO789cu0KXH7/3w9esvvM3pzLM0tX+vauXvOKUB//79wtvfnA15MO3/mXv/PcTAAAQAElEQVThHX/F6XxMnlDfjnQGO/1YCQHXKpqd0RLNe6ydPUkGmlXDEMEyjKxJwV1JIhZoGFfWw1ZGUDDIuEUbGE5kk0zbm7eOv8+hQpNuzoE1fTkm1WXjbkDXPRsF31QZCfNOvsBbMJ5JJ8tkWKnhhRB+3jalUajdlRWrJ74OPNf3mDV94piRPe+Pey75xd0X/2zNyhWtypWLHr7t5z9YeHvPC9wC0llyz+23nvWtFQ8/mKdYXmzuu/zXd/3udPwej6dsOqVHpI/TWAXrZTv4bmG5+NVq8bE/mNwO9sc4YTO8B09IeGTxaYSOrGm38dEkXoqEiJubFLK7Tki6ItaLNze+wnRFeSUi6KoJFc1GyBwGsaYfriJMQJIVyiafNniy8Nia1ZCO39bEc08GfXcL65WJhHwScejI6ry/55DBg3Z95lN7ZGm+4K9X3PjDz9/2s+/fc+kvbjnzG387+UtL7r61B9bn6bK5c276yVf+ftqJ91xy3u2/+OGN3//cvGsvsnX6O7Od/DO33vRRf6ywYot1hYm1mxNp7xKKrDfSGHhZDzItAItx55hVMChwSSC5FmmJZFZWISeSDDyB9MniU0UWv62JvhLxylF6f3+TY26U4NIGk/Ul5hMSDJ2kHn6rRwleDINxCB2UUkHWOtbsXlqaThLQ0eTASadmRgiu5/GafXftM8uPiSX33Db/hj8um3s3b3f7ZPoMMtry+ffN/8vli++6Zd2a9rvaTvhNB72g87Q/X2tBrmPt7F4p2iCVuGnVzsF0zVgtfi/eOvl+mFJamm4ooAOJKhafiLkIl+09g+Y06ypJY62tAm368mjhMESwquGqu5PM6YnjY8miAQ+DjyUuhjmCJ0sEC5M8KviQpVMzikU2VSUUIkyFMut/vuwF22+71cbrZx7fLD/LDn7ZLhuimauQNc91UcUOYNkTrqJsnIhxb1tzsm0yGCLwfTJtMtrAaOep6kez8tGlauo9h2kCU2vKnXIO2KRlW1fOjUbmT/jfzzAtxTtnKMxgMSfRR3sAf/Dwlz8a9XjmaTeAzzA2QJLvFhbHrlZbdFQdy43vAXwYWa4ikVh18haRvDoGj+c6wEvFY3+waLriYlBw/eINk5rsLX5PXihyIDRRbTL6bQVPNamYnDktAFGRVQ9FmNKevM8zakdmiL4M4jff2fOXi7XrtBjr/rXPC3c4/mNv6B57os4+8Z4DX9v3D7Keg11/8zytxby127kuFkYES5ZL1LJk8Z3BY/85EsHCtHiuXTBOJLOyCikSmjrhGT7G8anqxiPK1VeiZuXyyhGj0i60OJHrAbvF92v63Ct0pYY8EZoYE3fnS/BiVAroIjsZi97MoaQXFNyTF+n+qJp/+stDi5Z2+xPXNWv1naHy7s/XH/C8r3/qTT0+XO+OPA5nH3/3gUcepj9/6a21Zq13BletXnvJlffUPXQvhXUHgJHLwXTNYmcoxI+ws0nsdik6Iw6ERSf3SlHUIlSKznDhlfXumiEkwtFUm1J0Frx18ooG09WKStH48ijxFsEchavu7U6VdDE0KXQNH1L1jB8RfLJpYaiSphl+Jb3RVEJ+MlQlE2HFxYfmkqVrTvv1PdbxtbqfmwPkkH1mn/21ozaZof+0OaeP72P65HGnHPfuo97U951Br5Xd//rxOb+5df4jy3JdZLWiOFgsEler5uDaVbIK150kysawDxGT6c2QTQYZt2gDyIlsH5qOKF2wMAaUjIWyORGy+rS/ElDu+EQt7oYowVVXfPKyMHGoJFH3Am+e4bDSIdPJIIRyXGJcZXgiXW2U4cOk7aZJ1qvmb6948BNfv+nWOUvy714tXa5PpSjp87Hbs5523c8+941PvXnv3bYfN2ZEn8xjCvIhyp67bvPF/3ztjecfg+Z6ahct1e81TH37nEf+58TLT/3lzbEIZ125M8aCcjt0zgmb4UbEvJKouxdOzHFJY+v+mBPGxxIvhbJkTAoun9ceQxmfZG/exFQDA2k9NbuoV1wHp4U64bt89UbXpdLuFFkMVfBi8JLBNjyxyuC5swaRylpWZdYiId/VBTazEVaEKhjZgML43+9c/F8n3vjWT13139+86Y2f/PPt9yxRvP/nwfvswnf5Py78yu2///JFp3z859/6j3/i8YeTP3brb4+96+ITTj/hiLe86oX9d1Pm4UUrX33keR/78mVv+sj5HzrmoutunttaRV0L641FYrRqirzZJc451V41O8CpOQp5dbgWVGGJpJqsQm0GDQKVT+VQEEnOPSQdhcpYdDcn3mK4ObqdW7wGJNG6TqgRQcWYuHt9CT7msMIhu3YyFl29sSiEb2qLsBtVcdKaqaxfEwWT2uJla266Y9HixasvuLzfPx/R2B3PCWNHbrfVxs/b6an/xGP7p83aaHwf/wCiQ77t/vqPdy5bsfpvt89fvGQV64olOutiwYLctGrnYLrGRPGbdbV4K9SJAbJ+mFJajBsK6EBGATqKmItwWa5gKTpDzdyUdQ64ysKTo1o24twcpnMCLkL1nLsbVwiLT60Qx2SWGC1SC0tcK2wmI0sEC5M8lfiQpVMzOoqMLsmLwVOEUrcemq4JK2Nemuy5f5gjnf9/ep7+67/3npOIZnSti+XJZxWx3tgMlzVl26QgReCV9Z5Mm4ztgEFPNsm0HZqVj0jVtF6aNEXC4xNSfNW0rhzDKPe/+nlGncGZjdViY0LjLtRouWYsJ+Y33rHwV5f38Y9HqOrvsXzFqvvmPdxftjP+8MKljyzWfzy/M7h+/y+3PnjJNfcwGjNXy5VjdspYUHNPsxYFYhX4lYyQ8BbP+p0yzuMquqyuK5ArTiK+i/RbGzoh4IqYyJyh8uZkq4la+O59NRwN4VHoogUehKxSTgRF+1/9PIPJYgbToBhzJiSC1VnOSS5WyPGT37pu2Ypuv+IK6//52vef+PSX/MfbPvbdm27v9666854H3/eZH23xoiP3Ofzo/pV6ZviV9YPHXsSc7HtrFUwujmmV0FqYGTctWXxdt1gXJBEsWRR0XeSpqqemyrxhdMKz8t4Xj6i3eEMNHhthrzZCFjdBl+bgNQOSCdwj6ACcQdPJmLjJEoEvwYtxKxzciSdPFp9+EVacCIxsJDD/sibyXjpmQHPO/Us+dMLVOBv4yH/GeOovLt/llR8/5MgTvnfGHy69+u/zFix6ZNHSP1132w/OuvhNH/7m9vt++AdnXrR27boly1ZiN1D5c9+54tqb5jXr1Zy5M9rC2BR0WIBs7Bt+hD222VlXm8eDiUTDKNTBuJGFIawGbG1EzPvhrZNvM8FTbHyh1mh2tQithx0n13Rq0TDEStTgQ0rEYo7gyRLBwlAlxgy/ksGwC6aEG1+u6ZOHibDi+DCyMOhjkwyLQmgSpQl8IQLPCaGzfnfniadt6D9+PP97//mZo149bZL+IuD5F11/1Gd/vM/hxzxlz6M2ecERL3nT59/36ZPO+tWVaPIG9iPv2I9fcDbw0/GfnH/T10+9jqliTiZkNFkOrTm1aqRzRWlZqfaWKCC89iN5ed0Ysskg4xZtYDiRTTJt1XRE2/sJ1GTldjJwComnAS6aeuXAc89GzTUDVUgHPfFh3Qt3jzm8wUcCQwabE8jCQNIBJtFIY4hZExFJJSS8NZpk3UWarBh2rfEj6YVDRFDDFaMC8Z/57vVfPuVGnT3ac/jQwe86dM8bzvs8H4HstM1mAwe2/5YopXyuyi81x33kdX+74Iv8uQmfbRB81McPf/bX9x/zB+bJqUrRUVWMxipiXdw3RGDYB3wR7litJQ5k8bFi2B9TFj+SXoqEyNqGalIHKiGq0JE1V7TdNzUZx3IqA3dVdUU7T6uoKZoqOSVkZlNRDJUSFEmWCDaz1SprWZVZi4R8auOQ2QhLRx1VJR+1QDyzWJ1GFl+kzh1NfCKVN0fz6B/e8I7PXrZ8Zc+/b6GKXk/uCT4C+e0PP/LAH7/Gxxhf+dgbjvnQa3530kcfuPzrvFocdtBuQwbrHyL0qusj8NHjL/nQsRevXbcup4JgNqz2kBHdMcwpGz5ZfIeIdXEkgoVBgarIqkoXrZNRwlsMPIHKp7Ipm2ppybZ41OCx9MqsbIS6MYp4vHJEb07pRE1q9agv6//+VmWsJOfDtjRdkqkpiqcrxEyPoomCVU1JuCcfvkxq9p7z3Ivuetl7fnXNzT3/jULU9G24S/gY4w0HPO/wV+/+zK03HTxoQ+8J5G6+86G93nb6d8/6i1bEeczJKnGNhbKtzgE3LH7HukjGKjgqC0QVOlwn1qWoOxaGtTearqy7yCjo4AF789bJowaPRU02dChrM45LQIcu46oHwTTGV/gkVWleWIk7PopKmmrSR50IFiZ5N8RwvXRqRrHx5eR1KD00iUeEHGqy7lEU1jx54u2+kSZCM1yqksFP5uY7H9nniF+/7dOX3DpnobAn5nnvvCVHfP73u73xpzf8/UF2L2egVc7AbBYDEdGEPLuvi2ybFOREqIoilzVFkklL1qINWfRk+9GsfChQBakJqYlIZp2mSng3zbgWEdZ/wfj/zOcZrIWlYXNtWilP94yUuCNZFUzh4Ot+fvGc3d7y8/ce/cfLb5gL8zg+brhl/ge+eNEzX/2jn17Q/IlJTFKKGqsRQ8Uu43NVZN1J4ovAjxAR6nCZGZvr6sVIiKwYuevwYWTdjYh5d02dkTUPA6MevRjFkXEpeDdNpiKBSpf9n/o8g5Xk94HWa3y5VuLOSrSz7JTnat0CNbMzfnP7K97/651ee+YHj7v8tF/fftM/NuizLwp7PG67+5Ezf3vrh79yyS6H/mSvt57+4/P+Rkf15SJkX2aiO2VYJTQVMdy0DW+Mhm9EITmEQq4rrwq2G4MEZNhCwkLZZdEp6JgTxkcsLWpEsJlN28qKiZDF9oUrtcqnsvHKgW4UGSsMX5X0g+B70bLGEKESkAy2MpGtvniQysNwYv+SJlvkpWOGDdCEZ0AXabKaLWa4b97SH/3ilvcdc+nuh5+75b4nv/I/LvjMd64+7+I7L7/+AR5X/GXuHfcsWrp8Ne9k77p/8ZV/nXv59ff/8fr7z7/0zs9/78qDP/jLLff5/nNff+q7Pv27759z4x33PJLr0p6yapphi85w1VZudNcJ21D9CHuM46XorPIa2derGVl3eG9phpBU3LG0KYWjGCFkXT68oh6MhXXF4dUxfEwyigTDvhHhlUOj0RWac05okTkscdRVgwAnFrrmMMlzjl/JYJInG7j3rQnZTE/HNuniUQjNDKsDEWbYAM2Sk/SviZotWbb60mvv/+pPbzj8UxceeNQveez/vvN2fcPpW+zzw832/v6zX/vTfd/7swOOPO/AI39+2Md+/eUfXfOHK+9erD9/95yBFdFFNvYBn0HTakIlnAgz4BLBkpU1R8FdSSLGSUT6YgQFg4xbbAcKnMh67FLaUEgyLYwBNVm5nYxZZo2vYOBDvg/N+PscCFAP5R4lXjq+P1WiAAAAEABJREFUXyOpOPnMVgvjnpe4BEScdVbbRHJibIE3eMkUst5dEyFTRCSIu5iIoBm4smTQh0lb0ITUiZWAcNtMH5qCxIRY6rR5PNSqZtyQ4M0MVIkPTcL41UZjsgLJuqRVHGpGxLySQO7CTQzrioB8+O4MZYoLlCsfpvJEzHvyJqYalw/fk1GcsOVUlhOGZSoSyRNntlLyv32uGiJe6OreIli/RYQcCmkzW62yllWZtUjId81HVWYjrEgfml47wqhQmjWiU5bbRFDLSDfNyNJXykqri9YGncodCpVxh08GSkVWOzKDGGkajHzjq80TEWOK4CuHWhzgW5ow6cPgO4A0dSTCmfoqEX2tWhQyKxtZIqkDTyB9svhcS7L4qKUlSwSb2bStrJgIdWMUie4e1jyzWaX/mmB6aQvfNybOwKKSOJNhpS5PWfxIeok148PDMJnU4wSGCLasXxMFcxQg4VFIPnwZImhqL+juTggyGarIFg4RJ5/Z5CMsZXMvHTMo66FjYRu/O4+YsoHQxFVl3p3RGR3NjSyQUaQTXCfCzCJcVYSs6AwmEAJ9MKW0mMi6w6Mji9+xV3BIlMJRjDTJwsQMinr0tbCejFuLkYuADui3echGs4soapxqx/HIYS1qwtcZo5nDIAbvZvji2fFgUDclyICHDV6MAorgw8gaX4pUNXeVNrxyHllzeBgiWBiUal+8YKTWzECsTXrfmq05q1oUtDU5zb3r1ARNtbTmycOqexzac5JljiTTmlbRJuEjkisiLvmI4JNMS9aiDVn0ZFMtbW8+IlRBssa0lmuhHl2FmEQhXGIh7/h0lA0FfFh00uoTUjyihR0x0YZIhDCoYMlWC6P5CHhRI/1+DIO6FONQSaKQ8OYZhhdD2hyDhKY3ZfFhZDmYstV4+HFCNqsKmq4qwgU+fkenW2ZTM30lIQMiAo9NnTaPFwxxFsSEgdd1VT4SVa3hOZKVJlnXnFwVItIhYppQfoSkaWKqafiWZvSlrGHkaoaWZq6rJ1/l6IGAauF7MupF2KUQe8UJBZqNLlbnJIJEKaoO3+C7OBXHWqUCkCpu+qpWFS4V0sFbiSskxMSgIN/lo1To6uIzLhsRMcGL4RmMgpHNLjqFiRMMVEa6aQZvaTnAA4UavajS+iMr32MqbJxg2pp43swp3qz7urTeFkMXMVKji/Hlbsi5FKBw05LFd4AefChUTVNVa05YqlItbYlDiQSWrKw5YfwIOxY1ItjMpiXeZiJksX3hqm/lY/KcgUirSr7Q+mcrBYJTtebg0ZUT1hp+Zlv9olH2QFCQsQudvHthl80RM7fCwT1RbNUxZcNH3ksHD5PzkcAPhkAngx99SZuUxcQM0cqxFKRmRQjFDN00TSS1JINvNCVJwK0vTaAN06SVM0Obx2OG9WlGRxhIc7ow26POICZ4VoGP5Uw2dFiGFMLHEIdRxDx9bDAc1dEwTAhq1lVQCo+lqCZ8YkyGLZGWMcOXLtFgkpeuKQTDIRn8Ntl0IgsITzYtCvATxw55zjYTeeyy7aTnbDtxl+022mWbibtsu9Eu22w0e9tJOLO3m/Sc8LG7bCt/l+0mP2cbUpM53WVb2dnbNXa7ybO3n0Jw9nbVkiIye9vJRHjsut1U2e2n7rLtFPxdOMXfbsrs7aeFP2329lNn7zBt9nZTd91eEdntp+26w/RdtiNV7Wz8HabLbj999vbTd91+huwOM3bBx5LaEX/G7B1m7rI9duPZO8yYvePM2dvP2HWHxu4wc9cdN569/cxdd6iW1K47zsI+l/gOMyeOHV53yeMqctGancy91X6ylU1WbifDXivEpQaUAgd2m9oIK8L+W6NJLypkIy1jvHKYOHMwyl0EJ3Llo2V8T2uCdMkrLhW5bsh05wu8NZpk3QHRw4aEaSaz52630Tf+89lX/OCl152yz5lHv+CML+wWD5wXnHH0Czseu59x9O5nHrPHGcfsgT3zmBed+cUXVYvzxT3P1GOvM7/I48VnfrF5fOklZ9bHS8/8UjyO3fvM9uNlZx77srOO2+fM4/bBnnXcy7s/9j3ruH3P+vJ+PM7+8v5nfXn/ar9ywNn1ceDZxx949lewrzj7+NbjoLOPP+ic41959vGvPOf4V+lxwqvOaT9efc4Jrz7nqwfH45Bzvto8TnzNOfXx2nNOzMeh55x46Llfe93N5x955Znv+ton99tt503ZNzaSPWdvcyfZxLqfOtdud2O057HNXPtAySZfIoJaRnpqklUtNdLUJ6Timqh6IWPKEU8VKbqFdSXNLRLyQ4uqzEbYiVMLI8sJPNar5tBBXZ9867Y/+ezzXv78GdMnDSfz70efO7DJ9HGvfMk2Zxx/6KeP3Cv/q6Z1P93ZW11X9t1iV81RyKysLoN1YxQJ0sPCR8RQcNWi1o03c+fPVty4rsoBUtPQ3HhRHlruMHQlEogga06IU4otG/CasfVmYy44Yfe37L9FUTl1/348yg6wUW8/+DkXnvTWbZ4yWagbO89uGxfBnF3Ex3Im66Rxvc3I5fLq0HlNCRnS5ujINK8ObaZYlzVRJE1fHiVOJ+rw1ZurHl2phJcuZESoqgxeROBhZGHUVgmpuTQ/fNgzttx4Q/9pkAT+/YwdeMqmG330HXuwlewt+6/9NO1nXpHcba5XZi0uCQx8uEHG/nfy6Ejb3UA9mNR0J45m/NkKrtVzXKIWd0PcNh7q+p1bnSJtaHXnC7x5hguHUIcP3OGZifChL930Bc/cgP9wFmX/fvTagRfN3vKNB+6kq6Od1W7js6tc41J0rSIcu/0YP89Ah255jfARQwrlLqJ4aTlXjhN3CKcRV50DEXMMWSzTyFoynlVElNWQIvvQNHv3q3v+17qo+vdjw3fgiNc/V7vNzmt/tc/ac3yuUSQsLlu4ui5cKfkun2tvcUK7rCKbEYV7axo/Vqyjh4WK10g0UsQU0AhoqYdchehRuHusMqUoQW8OWLKykcWfMWnYjH+//WRH+nkc+71f8ugnWcMzp47daMKI2ObY89hbXWPyXLXmOzNcwp7Xq80roTNwc1OWiK6W1LhG5DiTVZw3pMaX53UlqpJ2D84QcVRoBYeFUX0w+CgSl40IPllZd7LJcz+hv+NW4xX/97OvHbjuprs+9dWzvvyD8/tKdovtvPUM9pMroj3PvWaj3QV57Lk5u002wi5r3uK5IkkSwc+srDtxqmSDx7T/bMV4DXC0BKCefamHlkUAnKhXlQJv8IQoxSrOAT4kTGvg3MUQ2XGrCaT+/ehzB844v+f/PahPjODsHTeNS+Hsv65LbjPfmTix2zDsdokIJD4RyFJ0Fr4ZWdf14hop6qgZ1fiQeLLF6iekRFGh3N3CuunLLRLhuqxJRSRKoGmbTpyJcY8iWZ1GlsiYkYN0ut7nSedcsssrPz5t9jufc9DHP3j0KUuWrXzpm78wdse3TNnlHZ119z/4yMe/fPqLD/v85Oe8/Sl7HrX76z7zzZ/+bsP/xWKnVMt/7VEnZqN163KlxjBEeGyy23tb2I/OuZQIjz9ddxtB4BN//JsXHPo/m77wiFnPf8/B7zvhzF/9mXjrsd0+/wm8434fYdOO+/4v93zjZ1ndzgf+F1VEwC6+8maAr/741/iLlizH54Hf32Ps6GFZKMu2MqysdltXuuXnVTBvXUHxiHqNCLSoIsKVSwughHPk/tDf54jTyuWdQcQCgJB6nKQ6tmzAawYKkNkjefnrfX7ntAvf+6kf3nT7fctW6L9pcdovr3j5W4+594GHKBo6ZDA2Hz846+Id9v3w8Sf96pob//G0zacvWboC50NH/2Sftx5TOyb3GO3zdtab5RUrV990e/2vfVz855tT45HFy/5yy93pX3nD7Tgjhg3ZaWv9LzUOes+XP3rsqdf97S5uzfHjRl1w8fVv/vC3eMDkY/gwTb5w8bL/OfHs/z7hrCtvuIPV3XrnA1R94ye/S+YxWl0pXRfKuKLxvde4hJ3rpbskrjdXgZAVjg6jy9jiTTrsmJLhiwSSZkEBN145TOXBFayha24SdPxaY44K2Qgrjg8jG1AYz6xswxNvGNx+H6vXrP3Sd3+R6a9/6k1XnPk/t/322AnjRs6J/8MNrTP1j7vnffALp3AJN5mx0Q2/+MIfTv7YLb89bsdn6Dpdfu2tPzjz4sR625+c98evnfwbHtT2zhJ5/s5Pw/K46q//wPK46M/6l7c7b7sZ/iVX1hvlz3FzzN7xKQMHDjjnt1f9/nL968uX777jbb877tpzP3v6CUcA8+JxyVV/x+GR/8j24UVLv3fGRWec8D6wtx/yIuI8GAb7/J23euSa77Ac/NEjh+HzwF/PQ7uvLXZjX1x7zhULVz67raSR5dK5dLyxSgRjYSMOD6O7IbL4lOGiqfcccTN5qK9TLiohTIh0a73D6J7KMLwYFTQMQlELDyPLwZRNI7afJ9+v9z/4CMltn7rxIfvMxmH3P/qO/XE6H8d9//xV8R9i++8jDpq60VhSI4cP+di7DsDhccp5l2H7fBz/wws+8qVTeSxd3v7/Y3SST99i+vixI4lc+7c7sTffcd+DDy0aO2r4q176HE4vuUo3By/7xDl9/rO2wp7V/AT58Nv3y38kt+eu2zxl06mkvnPq77GtBz99Pvz2fV+069YTx4367PtfPWmCPga8+/4FK7v/v+ha/PocbSeX0rk6/jh9nlGvo4dmXCpcZujiGuMVflJwIFBzHm5Y456g3LnQHows90H43F8iYfBcjE4j2+LJsBJZ5fp+3hM/Psg9fcvp2Hxs/7RZ3CLpp/1b85q/w9M3yQj2eTvpJwLO7XPmYf/px27P0ovHdXFz/OGKv6Gzy45bPncn3QeXXqX/Us8V1+t9BvEk77q3/ovLIz/zo5e95eh8zI1bPO8hyNbjxc/bLv2urjJr+sT0H164NJ3HYLWtZkVbHG7seew81yUjpoOuHRHjyz0jCueVMo9wWDwl5HOZ5Zojjx+vHGrkRC0Aomhxc1KV6tjC3WOVKaD0I20qIIsLH2EiuF46eLLS1KHf54KHl2RuzMj2H8UhMiG+mzOFveeBBVge40a3/9OA3EB8ixN86JElfI/i9H68+HnbvvKlz+YxZHC/74ufH/fB9TfP4WdcvuHY9ZlPfdrm0xBfvHTF1X/9R/5M4ZSXN1o8ML/+W0tumsuuuSUfC5csJ3VXz/9rk02OVwtSPIYPrf+fKPzH/GDn43pRGC5b63m9cv+xhKxwdBhdohZvrqjL8r2KL9J0veA5wLsbcV3TYvqEVB4sUISNL2/qQzfCHmGnNHlVRIgsPbCoM5I7UQIc9DMInhOF1vvk7UXmH1pY7xJOaTT/4cU4rce0SfXDkvkP1f8pDikw3jPi8HLN9yVO78cn33vQtz9zOA9+DPXOZmS3Z+uVAzV+suTPkXyFeOEuzwDgxePKG+7AySDOlIn1f7By+++/zBuFzscDl38doPNRCjvUGfgXfO/j6qDO/rPbzBH1dAIAABAASURBVC9pZ/+5RE6E/c+sbMSTSZ7LnnwJlDHJFpXqQzDPXLWEA4cggi0drwGFbKhTm1kE1YNz18TBK8OzzuShH5oK9vPM/44KSb5Bsfm45Kq/81tA+mm33KT+0czl8ZtkBq+5Ue8S8LfabBr2n35sNnNSjvGT8/7ISwUvWts8ZSZqu+2snyxX/fWOa2/Ue9W8h4hvMn0jLA/eJmOfzAf7TDssV4T9j8sS++xeis7Iasvjexu/xShpDsHVIS4LY6pFjQiWbPJ65eDKco3FRRJDBJXKeVOJSvhkxbh6JKPTgkCN6JR+wdOp8kQi0afZessZM6fqU7I77p73hW/9nBeM626664hPn9QDbv1Xxo/93i9gyD6yaOkHPn8yDo9D93su9l955DvN/Ejq+c96Wko9L24O3oXkj4zWK8cBe+2cAAPnL0E33X7fjOe+a+u9P8gvrpnaQDsw/rv63JF33vPgo5boyrGtHftPpHUFuSJScM+IQGtfl8w6hBI6ctnkwuigCGpyjVcOnXL5XFrmVNV697IBrxlScVWpR/AohEzVpBOR1MTp78H7hqM/+BoswOe+ce4Wexz5gtf+D29Ip08eR6T14Be/vD9uu2vu01/yH7u95lNP3ev9/BQA4DeFV+2t3yzw/+nH8+JtBxcJhdb73M03nrzR+NF8IkcQh1McHvvvuRPz4Pzmsr9svvv7GOZ5h/w32OIly/MXLlIb+JgVL0LsEp+PPesVH7uzeavbZ3ndc773zNPHsv9WOOa1MCMb14X9V9RdyeBFWl6dQra6CjhVHCtvvOconDpEraE+dCOsOBNTIxtQGM+sbMMTbzNKqBZNXBposgiA9fd46W7bXfDdD+292/ajRw7jl5H3vfEl3/70W/INpn6nasq++ok38gaC24jfaXnzyG+DpZQjD9v7J8e9u0H++eOLZm/dKn5+88kHkT1m620Hzu7x/gMnH2d/7SiG2XjqBH5DZpg1a9byunLedz64xaz4izkJbYD9+LsPzG8D3gtzb/X+f1x2arDP7Gq15u2r4y4MG2kZq1eKOLysOTzXBR8Lk1eHLD6WuO6YuAfi73MQpgYK3bBsN0SGC4eIk1ElPpVWu0bSxZiTrQamOan9iIAquL7nTttsdspx755z8QkX/vi/2HQ+QZoXbzxnTtNPnKwspXDf3HfZiVef85kLvvefV539Gd79feI9B3K7JPCv2MkTx7TeV3Ze4G986s0Z/+b/vLlTnwkZ5oZffOGW3xz7u5M+ev8fv3buN96f71QSu/Snn8zCoUPavyXBZHDKRmMS226rjW84T5/p3fyrL930qy+24pntYUvH/ivl7D+b2+w/WZefV5D9h+faQXA3JM/9QRY/QMJOlgiWE+LYUv6FfysriZgDRSbQKbdGnGCYJiOlYUhGpF/DT27+JGWTFxzR+rl77m+vzjekT9+8/eFH1vOhEy/vz9l+Cy7hkMEDM/i/aPlF6ZlbbzpsqD4s/+fG4D7jx+j6b4tUZrfZYa6l6RD3QXORM6Kw1etNCbwsTyXE69rrCjlXp+1HJBVgqdKfraSXtsT7BkTMrXDIrpxQGT4zRdgJSLeDR4GIcTd08s4E9WebgP6fa9au5SNw3mC+5qivfvbr5x76/hMP+89vgnPt39Z85Mzp//MPz/3Hxm5z5FroamjnXX7rGpEjIas4Ybe4XuwhAeLcARbXK31sp2aXzs25D+DwsVGJCpjjoy7rTpYQlibBZxgmrr0S+OBB9tIUvd4nH5Z/4YOH8Pvk32679+hv//y8C69lGH63PPlL7+ZVd72l/28l2X9dUa+7rcXjx/7LsPO6CMqygWSTNwWUKBSbxxX0ooASySTPVaYKq09I8YiWuKegza1woB8JTrI+7i8CIiMiJrKoBO5kyWBh0hY0XRMkSHD9j7cdvMc153728tM/9bkPHMwvLz857j1XnfMZ/khi/VX/l7P/7OzsatGuq56N5+o4B7ZZu83+K2nyuTrBuMGY45NNG/XdmBLXi6zAYl2FGhfRqpGKSyWvNOpScTHGV3deTBORD2DeTTOyaDZZEet/8on1O17zorcevDu/vwz/F36Kr7/L/+Gs6+rk9eLqaG/ddY3YeXbZ21l5SugIKRdGB0V4tZBrngpsCJpcO8iM6JWjcL+Y1A1MuMPRBQsNV1WiK5XJk4UP68ngi6fSPRnEgleI7L8fj88OFPbVJYXJ7z022FxR7TwZ+ew8nmxcX3x3LhSBOLT4mlB1uMrmdexSjCLUsU0nzuCQyawsWk02K8Uo4S2SCGOTjbDi+MZkKAt6sp+0/fI5y573gYd2eNeCo761+OdXrDz484+ccemKnOPu+ete/8WFO713AVnil/2t/u/ATr14BafnX7Xyx79fsc8nHt7lqAVfOqv9Z6e/uXbVfp96ZNt3zn/+fzz01Z8/tv/VRvZ9HCwLQwUbGy3D1WH3ibSsuSnhgHkdyfS8OsHoGgFFrciAVGqu31bwhHFIghOU8LkbTPcg9ZF0CskgZbVpHOIEhji2xN0AT7hwiL9zUKsgnsTHuX9a+bXzls19ZN12mw38x9y1Xzht6TW3rZn7sP7OygMPr9v/vx/+082rp08c8LxtBt3wjzWHHbuQLNPNe2QdzncuWP7Ti5ZvOnnAgkX+zV8u//31+h+2/fGm1e86cdHSFes+8ZqRO2w+6Phzl/3gN8speXIfsecYrg7XSDvr2mZ37bY5PtdYI7lzf/Cqj48bVlkinUyJ60XW3MTH9UpGf7bCFY0oSVMvjIWKy+os5kBRpM4dngmItPlOJnyY4KFcRU/689zL9SJx4OwhP3j/mNM/MnbYECaxNbo3jBeDxct9n2cNOffjY49/++gPvEJ/AeDrv9ArgV5LzRYsXnfGR8ed8M7Ru2+njy6uukWvK9+5QMAHDxr5iucO/crbR00e25UlT/bK3Nnb3P+8ilhmiN02x2OhMDiuK0i2RETGaiQVAvHMZqTEf5e2cF09/myl5gBNyk0PTwJMc3B/mSImhJijRVeKKs8cbcb71AR+Mh/3LtCN8NytdXUHDrBdntb+jPL6O/R/7skLz0hbz9LHaLffryCnPJ779MH5VvgZkXp4qROc8+Ba7Ak/W8rPHR6Ll697eIk/tFgp4k/Sg26FC8KBS+F5jbBcElknzmVxi2vBSASI6xpRZR28EsoEA99Ls1iXUQNnfDlPECrS0oRrnEmpxz0FT7ZN0i8UqAqGpBuTZZl5Jyn/SX/Gn3f27Louxhs/uisTee3TTzt0MAuSO3JYdTiJIttq5sBnPWUwj9fvMfztew9fuy7WSPrJeTCOxzW2sK7udefNTdmYw8nqJK4gflwX7qBgkickFDIg0dZBul45XITJqoYr3fiiVUleWbQywrm68HTFqSpxN5CltHCIOHlIskzMffbY/hv1VP7Lj2njde1vvKu+HvzlzuogvNlkvVTcfHeNXH2rfmpsMVVBsv09Zk3S/5bl+VsPPurA4Tz2eubgN+45bKMx6tJfyeMe//sd+u+4s5+xza7dNsfn6qgXO99xBYmw/2STbzElrhdZ4wLCU6WrJR3xFJj8XBgISZ0rpyLTFfUaMX15KwKqAPWhixRVma1WaQ9TFWD+epv+kYGCT9bz5c/W38b7/q+XH/nNxf/5/cUPLdZPmWz+jn30lxFPOHfZSb9b/umfLj3598tLsXftq2ACfdo37SWAN7mX3rj6i2cuPfB/Hvnkyd3+olqfVY9v8K9/vzevtPacK+HaZz3Z4vC5A+TG1cGne+XNuTo14s565Qt1GQvrLj6t8cphzTlX2toElYX7y5RNQwR1OrXr3ZNBnWzh4MFHgabv0Lzx9if75jhw16FvefGwEUPLzfesefrGA1+6k+6VfL+5w+YDT/7gmE2nDPj0T5ae9NvlvLE45UNjt9v0UV45nvuMQbwPXbna33Tcwh/9bjlvS495s/4eORvypD1u+Pu9sc3sPD0dn53Hk22uFxeBeO4/90/62GSIwGdWVufSwdcVNPkijfccARYIV5RrDwEX4eZKR5oINbiwyeC3SSbzhgd1qSWfmvMeWnbBZU/q/wB2ndurdxt69sfHnf8/416/x7AHF+qVY+ZG+tHAgDs/ZdBZHxt74RfGX37shNM+MvaZW9Q7410vH37Ldyb+1yH6/QXssD2Hcfq5N+pfLXDKHfb7z4//2SfH/fkrEwl2/Dk8ySf88cs//PXBBYvbe86VMOc7ln1W79xzc67O4GEjRo+fNHLcRqOw4zcaNaH6oyKCHT1hsqyyk0aPnzxy3KRRLTt+0ihlJ+kTUtR1/egU6vRGnbPoF8ZdB5Mli48tcTdwfxAuHOL346wim5qVJOpMXD58/OUPLdKvl8SfhMepF63Y8yMP8wHGhTes4hOwX129csSQsstW7d9ZmGH6hK4Jo5ke9zE8tpox4Em+LRju4YXLPvDZM9hb7ba5hnZdEd0Z8QoNk4Ehw0dOmr7J6AmTxk6YPGb8pDFhx06cMhpHjylj5E+SnTh57MTJoyE3mjxG/hTBE8NuNFWvsuqHMA96uLoS4YxryjWmt+awmMOcycgSwZJtW04smEZBDJEOzQcWLPvUN64M5SfDvOr5Q9+z7/AHH1n3tuMXvf/bi8eN6vrGe0dPHpdvs56MAR7fHv/xuTPvf1D/GEJ7rmtjseUde266OkOHjdxo2iyi69auWb5syYrlS1eExV+5fEn42MUrly1VBLuU06XLZZcsX7Z4BYz8pSuWLqmfkEY/Xj5QLxy4roa8MYIzAZFwPW3hNcM8GC8cXHHQzCYfYcfq3gqerLmd+uvbjjzmkqXL9duBIk/kc+AA4+b481cmnPHRsb/6zLiLjh7/7Kd2e9l4Ips/ntpLlq084lOnnnnBNdpPq7uqDWfnm72VazZ0xKgJ0+udMW/O7QvuvWP+PbfPv/cfsvfc8eDd+GHx77l9wT23P3j3bQvuvX3+Pbfhz7/7tvn33C577+0P3nPr/Htu65o6c8qUmVOmbjx1yoypU2dip0ydOW1KRKYqMg07beY0UtM2njZlxrRpM6djR48bq/uJyRhK+xD3h9e5WQP3E/eNGBbhkTXnvuFe+ekFt+5++NlX3qhfyVT6BD8HDbRtNx246eQBepF8gns9EfJXXP+P573qmJPO+hPidT8td5KANrfEtrLbQ7kzpm5MdO3aNfPuvn3NmpXJs+cEsaXoZbxQZLpSma3WUtMrGYcuguG4WuRJXMswZFzPOMFI3KQ7YuSIsRPG0o+sevFU2rgniNBPE7iXoiMREljiWNg59y9++Xt+/tw3nH7EFy760Xk3X3bdfX+87r6WxbnsWp029t7Lrl3P457Lru3rcc3dl11792Uti9PtMeeya/p9XHrNXZddc1e1V4ePvfquS6++87Kr72xZnObxj0uv7utx1R2XXn3HpS2L0+1x+6VX9f245MrbvnPaZW//r1Oeud9nX/rGE+68Z4E20pzdrHvuzvVq7bYEHJ96AAAQAElEQVTla0bcGfw0mTfntjWrV0KW1nevm3iq2P3Q4VqUkAtDmoQbvLmFi+1aMG/BggfmL5jb2LnzM/IQztwHF4R9aN78+Q88+NDcB7EL5j64coXeVA4bMXzM+LHooKI58FzTa2LdoOG7OpE1RnBFoMSb/NvufuS0X93yH8de8oqjzjvwyPPC/vwVR/5Mj6N+9or3nfuKI8898H3nyB55zoE83nf2gfVx1oFHnHXg+7BnyjkCe+aB7z2DxwHvPf3A956OPeCI0w94z2kHvPe0sKce8N54vOenB7znp/u/5ydpcfZ/9ynN4+T933Xy/u/G/vgAnHdhf7z/O390wLt+tN87TzrgXSft964f7o995w/3f+cP95P9wf7v+MH+78R+H2e/d2C/v987vrff23l8d7+3x+Md393vbd/dT/Y7+7392/u+/dvY/d72LR77vu2b+73tW/u+7Zt6vPUb+9bH1/c9/Ov7vvXr+7316x/83Fmn/uKqf8yZz1Vkx6rFi53kyK7KZSeLDWteM7gz5t5929o1q8jCUKU7wL21/1wdVRHhSqS1moWnKrNUUdu1auXK1atXr1q1chVfYYisWs25TlaurHb16tUrV61cvWrVqpUrH3pwARat4SOHj5kwDhV6t7qirh5xD4Zvyrbm6JiJLLXY4JUwvpwnAVeV6R7qYGA90kYWyCgyRWCI9JjBWGJkq2EG7lrrT9ONLMx6NUvpNoP6Bq+oS5kz/JxNtqUpeQI6rG/OFt+aM+TCOOtFwmJv8d2NOO8zxjevGXPn3LZuddwZzZya8LFqBo9yV/RwLKtSKxpy4s06G049INyNyXzdgrnz6/0xfPi4CeOZGC2tOfgQcFlzU6JRI2TO2KgpzGny0nTO6NDiG6byZIlg6ZWMfNSocZdaWnOybVKQIlT1ybTJGAsGPdlUS9uhWfmIVE2L7qYumXWaIuFunZqx0gj35NGhQjbSMhYMCkyT1lDTSZIwnCDPnTEh7gzeZ+RrRs4gNVD3UtQYXleHGvcIh+1HE4XkuTnEgbVqUGj54uLKQcPQyOrnGbo/VixfYYV3yMPGThi/bp3DJJ8K8IYX03Bs+cnIQrh3aGoS4mi2VtKHphYbJOXohkInbxEhQ8dACFS+qpEQIyFcMXL1ERk6RHrPgEQpqiYrHnVfjyYyrlXEXnFCFZoI4EslantqagYXaZ4MPH3wIYnLwlgwMuz8qLwz+GnC+4y18ZpR4noFb50zoJMz9NLU76dGNDTF4Jtm4OZQHBV6U684AXLM4SKgybYtJ5Yy6x6eN5/7g6qhI4aNnzShdX+EgAcohbYmXjdNs9ZKqqZ4eqHJPlrMYFGFZUIiWLLEWrbhjSy+kXPHciSSPGrwWCJtRiEnEoxOeIaPiUmYqv8ZUIPH0qu7pllRWWaxyGFhZEOTiDFfzolVonaUC9NkHU4hHamSa478Br/P0LVXFV3amm4RQrtqujSZkAgrUtL4sxXnVEXQRDmphOhCBE71HLyilWH55g/Pe3DFihUkhw7j/piYfxRugISCR6HyNDGPsGw3TXiy8KHZndEZCgYjlwNuWHiqTGrMHKVeiqDKk4WJhKLu2OjLUQr4WrXLb8+5Pt46eal4aMYMUjO1bDOOS1gH9Nu8E9EZuLkBMb9RalLDJ8eZLKRR6sZ3EQ5RXLMhw0ZOmBa/ta5ZNXfOrY/j+ww60Ddn6LJwmYxF4CrH7nidkjicMZk7PllZVzZ5Bs/7g7juj40mBA9Y+Z6acKHPUSQH1gwUmkTkmnOJ8UmmpZcp0aHZnSfrkQxeKBGq5LnLmhOJLGFHmYNFG7KMK+uOhZHtzUeEqsymtdZaUFSoKuNKM7L4vTXRoUI20jJWuxOHlzVHH4MPWeIkRvahw0e627p1a/k8Y+2a1cnDVDKgwgTWn6ZXMg6BB2mKOzYmjz9bCQKTPbAl7gbUhXFgENKc0A+fysaPJK8f81eu1N+mHDp8+PhJE/n5Irxh8Ds0ozVlkc31kGXhJAjjV1t0pFYgHelLd51Q5D14QsIji08VOrIWa3ZZ4qVIiLi5ScE54IbFJ2kiqaV35U3ZamBiBrLdGMUZPzQDJWuQ7mponjyRnpp0dOlTnAw8dfiQyWtOCyZJl5oVWV+7ljsDssT1Ct7Ee/AWjHsJuTCKwxu8yXcZAk42Z+DE+CJRSn5sGIg5KqxKnHJgbs30TEwJoczKWs3Kd39In3/E/TFs6ITJE+kk3jyzaUPNwrrpy/H71CTJJFiyLYYZ0CGCJSsL0UxIhDOYFs8MwahLZmUVUiR14AmkTxafKhTwUUtLlgg2s2lbWTER6sYo0rF2qx1bVah145mDPW9ZuFDgCCnXnKuDT4QJM5IKiniTVcJl4Ftq7mLMWzw6YtzRZH755mkhyabVn63gQaQtcU/BQRQO7sTpghXDlUgVl1YwJWc1t4fi/QckP18mTNpo8NCho8ePHzdp4riJE4aPGoVY8IiFZhp3Jk4F9BuGo6ODJlmq8GFk++ItBiUrXvJufc1JJpjIoqNzJ0Lf9fKmbMNrMo+1W1iXgiakY/iYZFQVDPpEguGYfF+aJIMXaQznFteiugoQ0Rlgb00i1pohdIhoY8LvWzN4qQUjHnnzMLL1lQOVzGHJyTIZC+WkoVGhB5brlDxJkcwNo4Q/PHfeyuV6/Ri70YQZm87iU3ZulGEjRowZP3bi1CkDBg5MXhXBh9Eu99akF6uVpY0F4x3WnGxVcxcSEfhOzRbTJmN0GGaQ9b41K9+paUGatzXpioQT0TbjSlNukB62g2c2KmRBm2y4Tjw7sg/oi4kQ2R6aCvelWYoaw6Mg6xusiRo9sBJQFS1yhvqeg8lK3A3oCuMQv6OriiedqCQRvpLu8JxJKARRkG/O6welA7oGLl+6dM2q1UsWLlyxbCnZQYMHjZ04IRksESZoraQPTTq6pGGSL0TMKxkhIr1ngO/OUCYdw8j9v/d5BnulFZnW3tw3VuJ6sQ3WfV0i3QsH8zCk2SSngJ2Bd8cgoyyRnozShN2KdaFSexPV3ilKxEiaG18eKmmJBINiMNlVlggHcOp4F809sWTR4nn337/okUf0RzP3z4UfMmTI0OHDxKRa2kaTOAyWwRHBpmbLksXXTDEDJBGs+ioRc1q1KGRWNrJEQlMnPMPH9MUj6t7wxlbBYyPs1UbIYvvClQ5y8l2++DipfBwsIjLWMEzvoQmghPyqAxMRGXxI81SAZV00h8xI4T2qhWaqpbU2D1lQcKeKWimYK2KOTzYtWQU4uOuVo3APmjiIIjxok5UKV8KUxScZjN5nhJblZEZXq/zgwYMHDAD0pYsWcQjeVq/iT2b0nw4eMiz+u+59aUojhHprRrg1A9vupaCtjtGWJk4VCUVZvwo6mci6KxwFrGW9vCnb8G1Nc3yaGV9kWQWWuR2csA49ZrDOOVt86DCD1MKnGBnZuBaNPIH1aaJgvTUl2mPOer0YlnGoEhJ9Wz4daYYlkpr4XXA6Z7QoTZ8zctBk02rNrTkgI40KWbnRiSp6l66uiJDhIzHHT01fp9fzAXnjuKbvQ9O9p6YHmdaUdUcScQ5M58nL8yAr40DZF9QYK7KaMBLr40OBKjHWS5NyJaSfjDRjZyLck4ehQjbSMqnpUsgJ2QeLRJIlTmLkUEvSnHDyUhNqpahxYQLrIDv4SrqyUIHLV0fOrUMTQQkpS5Vcy1cOEmAKOK6qeLobrakPP5Jeio5iPAxMHDE5N3bNmjWoUzRo0GDhqbDOBw4exExrVq/CSsW9WkEpZ+ro8mEMCfyYoZIREh6a0QVT+e4MZYoLlCt/vZqqRl589sVaMyEJ91IkFGHTnBaaXq2S5lKJCGOVojPjC0SlHIwZFHVX0hwfEkQWxoLxaskmryyQe+F1xZUNkLD8ZNj5QoF5GMVJG7zJr0WubPLKhiZM+ITNOmZAp0vn7tUaX84Tmpz65WZQ46HrNQufjPJR0OJXr1zFn+8z0piJEwYPHWqlDBw0cPzkjQYOGEBw2ZKlIvFCk1K6YFEzJdQFTVwiWLKyED34UKiMqUqL62RU5uvVVBZ9tNOi1uJRk4B5KysmQt0YRaK7h4WPSKuqD03v0IRreEi55rrGyeCzF+bZEZYZahbUHFPnTD6ttfmq6U6VakMtq1AjW22Esku4le+CoBIrDl3qXeqtrtBkS9yD4RsqdDLIFh8+WeL8oHpo3rx169ZxN0yYNGnaxhtPmjYt34cufPihNatWwkCmpupCCE0i4bpsXzNYoU7ZaAvuxt1grqjLEipFZyjgK+uOz1pk8dfHWycvFQ/N0JeaMay3GbmEdUC/zTsRnYGbW5s3qWntJMOn2PgKHoXqqolTxRFQfE3oLFxlics3gfha9Ho0WbVH92DEG1/OM2cggpAsXR2XsKPJK0f9f6wQT5opSGKZGKKpcbJEspQsfLXt3kYWfu3atXPvuXfpksXrXP/y2N1XrVg57777ly1ahEIPTXpRJWt8OZrwbWtOlgi5FkMEv0+mTUYbmDpn7k7aDs3KR6RqWsxg7b5Ob4TcrVOztWrvyaNDhWxUyVgw7sSzI/tgSigCias5OzRFmsMkD0MEW4ogeBRkN1wTNXpgJeBS4xkSpSgk1zxcZenLK4feJ6qKJ53ArOZEO7SO6ESY8ZSFJUJ92sLrCiQEVjhvRdctXLDggTl3z7333vvvnjP/gftbrxlUwacCFa31s9pGjbBLBrUIFU6IyedZZ4AnLDVikEAes2FYBR+2qAcnwROxHpqqptSEBBO8oi6SUCmUkaaVx5zaK06oUl+SJhKfSOXNw7fg5cNXTQ4mHtL4chdjnm5YZZNvMSX2lqxAOjbrQoy+hYOpqsUbvD2Kphi6g2H71+wyQ15aqMtzdWI+wurNfnnNEkmGmOkrSK+WrAMymQ6kOQH0tatX83uKlBlFcyiOMgRqVGHJgrYsWXxxPfhQSJ4Jg3EU4FGTVUiRYHTCM3xMzBkKIumXc2KBvGblwjRZkREyLkIHg5zCTcTipM4Qh4wobFU5wi7LUwn5VQcmIjL4dDdPBVhmoDlkRsoT8HlGiY6y7tlRlt9WFOdJlCthsRKXZZrClTbRMlGaNbKueL1C3uIlRFa8XGc9vRgJVUau48PIevUjjCZhZwaUyG6Ypqtjo0MVO6uIeaOJmHfTZNUN32aCZwdQkG0xkiegA8O1eRSKzoI3dSRCq9BhBnKcySpOKQqFgxHFldWBCEzlIRtNIn1ogoY+A6Ej21yvLKVKSDAtv5KtjqDykUeAnSHvqoo4rxxK5jlW87X3wmFJZ2n6MEQYO/uJ6IeHbBhPHgUiWAbpqeneyZN1SQNyUIYIJ/I8SHMiqZaWrEUbGE1ImyTT9uYjQhW8Vk1NRFLNKVdCx2TIh3x076UJQ4VsVMlYJYk3mm6RIAJZ4qRTkziTEE4ehgi2FG1xYYJumpG01PQ4UUeowOVLjfNgqiachJSVcmSTJ5OMqoLRJ6Sahnq4XDMWPCLV1A4niQAABwFJREFUePSOk1rvXrhPsQTdClo4IR+GEOdOGL5aQU6WhGmx8jVH9FXE2rzmpszE4FOFjqz1YCRE3ADlcsAN696XJqJe+eyLtT41YzQ0TXzt7s4iSEjFFWe2UnRWNeEj3mKUNIeADMZzKvy2ZjNDiymxtzDmJr4/TaUpdoMPP0Bk1DFn4MT4IlE0HLRAXB1IBulOklT3OQu/eDYENDVwUO4IkjBwdwwxRUw+qyKCJeuAUZVZIlRlVtaciEjqhepAJBlOYNKHwXdUGjUinMG0+FwtlkhmZVXmRFIHnkD6ZPF78ogyiRKxFqs2wl6tstbSREF750GmNc+s0c8dS8eMRGkliTODLE8lKinXPDXJSB8d81RQxJusUJexsO6ZlTX56quTmkWTjm2+OxP6FjZ48+SN7qlsnlkiKHfVydxR5LzEPRi+wdHJqKQG654+WeLY4JUgHggBV5VJrYOB9crIlU9fIjC9eSuCyJrAR9V0a91PUdCnZikdmh28oq5pWQY+zaJvh6ZcwjowMwz6WEK2fs2Awnij2cf7jOzbW5OI9Z4z5MJIUs+4XjjuxjhUke02Z+yJpqWTIFyvfESo4kgVCeKyjWa8cphDoEuuWnMDd8fUSvNkiDhczo2K6wymxaMQTOVhiWCjK2Dlxbi3rTkKbTIKiFDVJ9MmYywYpGX70ax8dKmaFt2t3ddpioS7dWrGSiPck0eHCtlIy1gwKDBNWkNNJ0nCcBLyHWQwdcKoQrMUNYZvXWkUkiFiSjgRkXEIPDRRowdWAsEABF+KQnLNw1W2P03ies8h2qF1RMdUQtM4xAkccWyJu4EOpItw/d6vSXi6MzFzK+xebUDUSoYyd3wYWXeS+JWMEBGUcMXjeeW7MxKqjFzNgA4RJuwxQ8yparIboImMS6H5LIEqNJmKhFRinp6amsFFmicDz+z4kMRlYSwYGQJBmiwnyZTY2/CtcwZ0coZemu3XISPnUss5W5pWNQm7MUOzrg3RLMW6oiZ03Y0vbJRi6EgAi6/58CKLsdqVfK1qM+amOVw5oSojwsQwnLRs1YTrwYdC8iwLHosCPKysQk4kGJ3wDB8TawkFkfTrNQNq8NiqlkyEjC3xqkAAOSw6sqFJpFUlX4k2300TLrIcIeWaI9/26Wt1FTDqIqhGypP4eYYVRnFmqLOxA3FF+ISUies9yKgtrvs6PcplVR8noRXGnSo3ZbVCYu6lCMI1N7JUGQPoBJcQnouAlOul6AyGMyw6VDGDomIo7mRcWXeRUfBovHXybU1zfAYyvlCLHWlcwq6qYNCvZOecLb6TCZ9iJpblu8h8AzXpoo5MEsV0JKKG1mPOer0AyYqhQTAtPwLZ19uachnKqaID+pxUsnPOWBfZLnIoYqFRqXR0IoIKWTiHiBqORLBkk1fWXZaqHox7MsnDoI9FQdaUBSFLxAINE2oetjJu9HNZFCzGQoGYrAeZtjcfEaog690WkeiIZ6ZEVcaVZqwCH0YWKiLGl1cyqzIrG3F4IcFj8KOv8jFynZM4k6CQPAwRbClqI9o6yFQ2h4eppA4WeJBkmRsrAY+kmYSUpUquefIG2Y8m8ySTPDdHaKWJGmrb9Y6i/mSOpuZGZWbpV5lISAuSHFaQk4U3si5fexFZRcxbPDrCTQw+Vcwnaz0YCRE3QLkccMOiT8R68aZsNTB0t16M4jFaKKBfu7szFYmckzizlaKz8E2rcOm3GCVDH9L4Ittbs5mhxRS+XyHF24ZpNq8Zpi+mjZkc29K0QmNmYzQzXMMnKUZ8oGEUJ2HMUBlcAkGaLDcHI7uBu845MX3JlxbnriwGhoiSpggyURRkRDKbliw8FgYNWQ8yLSrM7c6x8qGQPMuCx6KQWVmFnEgyfWkqK5JcKEO2eNQkQJcmKzJC3RhFOueUpnSaKvktxirZWoXjRZYjpFwYHZRpz9CKuHMpIbvN0PTShPjmmW1rUsVJ2LZmRDCNmmWVWpm6VDV360+zdUUsGM9/K9srmvXSdcfSr64hEjLu9K6TeYuBdbISlysfhogmo4uJxCeJpoUoWRNIwK0XUwqsB+PKuuOvR7OUFm+dvKKu7uwMPs2ML/c2I5ewDujD9D0nE1KFiklNDGj4FCMp2/m9CAnfMOKBFCHk4Xp7htARQzJ8qQVknZrMYK6wGaB440uR5ImQkFV3XMKujTGH5wRatoemR7bFlPhtBU41GcXSOzh1C99QcZ3Ry0BdKvSW2/BGzoPBKhE+2YhHIKrMUaAWnr6yEcHvk2mTLM6lgB7ko/CdmqYqrnerr9MVCXfr1IyVRrgnTy8qZCMtk5ooME1aQ00nScJwEvKh1sG0VwTqXooawzOhrHuEw65XE32RwVRNzkOilA5NuaGWysFrLcDugXvgLp8sui7e3P9/AAAA//96w1nhAAAABklEQVQDAOR8NN8f0hCHAAAAAElFTkSuQmCC",
    192: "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