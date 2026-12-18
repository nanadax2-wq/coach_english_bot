"""Feuille de style, script et icône du site (servis depuis la mémoire : aucune ressource externe)."""

CSS = r"""
:root{
  --bg:#fbf6ea; --card:#ffffff; --ink:#14213d; --muted:#5b6478; --line:#e6dfcd;
  --brand:#14213d; --brand-ink:#ffffff; --accent:#f4a300; --accent-ink:#2a1b00;
  --ok:#1f7a4d; --ok-bg:#e3f4ea; --bad:#b3261e; --bad-bg:#fde8e6; --info-bg:#eef2fb;
  --radius:16px; --shadow:0 1px 2px rgba(20,33,61,.06),0 8px 24px rgba(20,33,61,.06);
  --font:ui-rounded,"Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;
  --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){
  :root{--bg:#0e1424;--card:#172038;--ink:#f1ede2;--muted:#a3adc4;--line:#2a3555;
  --brand:#f4a300;--brand-ink:#1a1200;--accent:#f4a300;--accent-ink:#1a1200;
  --ok:#6fdca3;--ok-bg:#12331f;--bad:#ff9d94;--bad-bg:#3b1815;--info-bg:#1b2745;
  --shadow:0 1px 2px rgba(0,0,0,.3),0 8px 24px rgba(0,0,0,.25)}
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 var(--font);min-height:100vh;display:flex;flex-direction:column}
a{color:inherit}
h1,h2,h3{line-height:1.2;margin:0 0 .5em;letter-spacing:-.01em}
h1{font-size:clamp(1.6rem,5vw,2.4rem)} h2{font-size:1.3rem} h3{font-size:1.05rem}
p{margin:0 0 1em}
.wrap{width:100%;max-width:960px;margin:0 auto;padding:0 18px}
main.wrap{flex:1;padding-top:22px;padding-bottom:40px}
.skip{position:absolute;left:-999px}.skip:focus{left:10px;top:10px;background:var(--card);padding:8px 12px;border-radius:8px;z-index:9}

header.top{background:var(--brand);color:var(--brand-ink);position:sticky;top:0;z-index:5}
header.top .wrap{display:flex;align-items:center;gap:14px;min-height:58px;flex-wrap:wrap;padding-top:6px;padding-bottom:6px}
.logo{font-weight:800;text-decoration:none;font-size:1.05rem;display:flex;align-items:center;gap:8px;margin-right:auto}
.logo span.dot{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:9px;background:var(--accent);color:var(--accent-ink);font-weight:900}
nav.menu{display:flex;gap:4px;flex-wrap:wrap}
nav.menu a{padding:7px 11px;border-radius:999px;text-decoration:none;font-size:.93rem;font-weight:600;opacity:.92}
nav.menu a:hover,nav.menu a[aria-current=page]{background:rgba(255,255,255,.16);opacity:1}
@media (prefers-color-scheme:dark){nav.menu a:hover,nav.menu a[aria-current=page]{background:rgba(0,0,0,.14)}}
.who{font-size:.88rem;display:flex;align-items:center;gap:8px}
.who form{display:inline}

footer{border-top:1px solid var(--line);color:var(--muted);font-size:.9rem;padding:20px 0 28px}
footer .wrap{display:flex;gap:10px 22px;flex-wrap:wrap;justify-content:space-between}
footer strong{color:var(--ink)}

.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:20px;box-shadow:var(--shadow);margin-bottom:18px}
.grid{display:grid;gap:14px}
.grid.cols2{grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.grid.cols3{grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.hero{padding:34px 22px;border-radius:24px;background:linear-gradient(135deg,var(--brand),#2b4170);color:#fff;margin-bottom:22px;position:relative;overflow:hidden}
@media (prefers-color-scheme:dark){.hero{background:linear-gradient(135deg,#1d2a4d,#0f1830);border:1px solid var(--line)}}
.hero p{max-width:52ch;opacity:.92}
.hero .tag{display:inline-block;background:var(--accent);color:var(--accent-ink);font-weight:800;font-size:.78rem;letter-spacing:.05em;text-transform:uppercase;padding:4px 10px;border-radius:999px;margin-bottom:12px}
.tile{text-decoration:none;display:block;transition:transform .12s,box-shadow .12s}
.tile:hover{transform:translateY(-2px)}
.tile .ico{font-size:1.6rem}
.tile p{color:var(--muted);margin:.2em 0 0;font-size:.95rem}
.stat{text-align:center}.stat b{display:block;font-size:1.9rem;line-height:1.1}.stat span{color:var(--muted);font-size:.88rem}
.muted{color:var(--muted)}.small{font-size:.88rem}.center{text-align:center}
.pill{display:inline-block;padding:2px 10px;border-radius:999px;background:var(--info-bg);font-size:.82rem;font-weight:700}

.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;border:0;cursor:pointer;font:inherit;font-weight:700;padding:11px 18px;border-radius:12px;background:var(--brand);color:var(--brand-ink);text-decoration:none;min-height:44px}
.btn:hover{filter:brightness(1.08)}
.btn.accent{background:var(--accent);color:var(--accent-ink)}
.btn.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
.btn.small{padding:7px 12px;min-height:36px;font-size:.9rem}
.btn:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,button:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}

label{display:block;font-weight:700;margin:0 0 4px;font-size:.93rem}
input[type=text],input[type=password],input[type=search],select{width:100%;font:inherit;padding:11px 12px;border-radius:12px;border:1.5px solid var(--line);background:var(--bg);color:var(--ink);min-height:44px}
.field{margin-bottom:14px}
.hp{position:absolute;left:-5000px;height:0;width:0;overflow:hidden}
.form-narrow{max-width:420px;margin:0 auto}

.flash{padding:12px 14px;border-radius:12px;margin-bottom:16px;font-weight:600}
.flash.err{background:var(--bad-bg);color:var(--bad)}
.flash.ok{background:var(--ok-bg);color:var(--ok)}
.flash.info{background:var(--info-bg)}

table.verbs{width:100%;border-collapse:collapse;font-size:.97rem}
table.verbs th,table.verbs td{padding:9px 8px;text-align:left;border-bottom:1px solid var(--line);vertical-align:middle}
table.verbs th{font-size:.8rem;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
table.verbs td.b{font-weight:800}
.scroll{overflow-x:auto}
.speak{border:0;background:var(--info-bg);color:var(--ink);border-radius:999px;width:36px;height:36px;cursor:pointer;font-size:1rem}
.speak[aria-busy=true]{opacity:.5}

.progress{height:8px;border-radius:99px;background:var(--line);overflow:hidden;margin:6px 0 18px}
.progress i{display:block;height:100%;background:var(--accent)}
.prompt{font-size:clamp(1.8rem,7vw,2.8rem);font-weight:900;letter-spacing:.01em;margin:.1em 0 .3em}
.answers{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
.fb{border-radius:12px;padding:12px 14px;margin-bottom:16px;font-weight:600}
.fb.good{background:var(--ok-bg);color:var(--ok)}.fb.wrong{background:var(--bad-bg);color:var(--bad)}.fb.skip{background:var(--info-bg)}
.fb small{display:block;font-weight:500;color:var(--ink);margin-top:3px}
.mark{font-size:3.4rem;font-weight:900;line-height:1}

table.board{width:100%;border-collapse:collapse}
table.board td,table.board th{padding:10px 6px;border-bottom:1px solid var(--line);text-align:left}
table.board .rk{width:2.2em;font-size:1.2rem}
table.board .pt{text-align:right;font-weight:800;white-space:nowrap}
table.board .days{display:block;color:var(--muted);font-size:.8rem;font-weight:400}
.tabs{display:flex;gap:8px;margin-bottom:14px;flex-wrap:wrap}
.tabs a{padding:8px 14px;border-radius:999px;border:1.5px solid var(--line);text-decoration:none;font-weight:700}
.tabs a[aria-current=page]{background:var(--brand);color:var(--brand-ink);border-color:var(--brand)}
.credit{display:inline-flex;align-items:center;gap:8px;background:var(--info-bg);padding:8px 14px;border-radius:999px;font-weight:700}
@media (max-width:560px){nav.menu{width:100%;overflow-x:auto;flex-wrap:nowrap}.who{width:100%}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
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
    '<rect width="64" height="64" rx="16" fill="#14213d"/>'
    '<text x="32" y="44" font-family="Arial,sans-serif" font-size="34" font-weight="900" '
    'text-anchor="middle" fill="#f4a300">EN</text></svg>'
)
