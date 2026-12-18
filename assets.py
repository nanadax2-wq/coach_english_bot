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
.progress i{display:block;height:100%;background:var(--accent)}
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
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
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
