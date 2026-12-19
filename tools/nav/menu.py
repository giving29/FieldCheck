# Single source for the three-menu top bar. Generates the markup used inline on
# the home page and inside fc-topnav.js for inner pages.
MENUS = [
 ("Leaderboard", "/leaderboard", [
   ("The board", "/leaderboard", "Every graded athlete, one scale"),
   ("Football", "/sports/football", "Live"),
   ("Basketball", "/sports/basketball", "Live"),
   ("All sports", "/sports", "Soccer, tennis, volleyball and more"),
   ("2026 NBA Draft call", "/nba-draft", "Sealed June 11, 6 of 6"),
 ]),
 ("Intelligence", "/methodology", [
   ("How the read works", "/methodology", "Eight facets, against the greatest"),
   ("How the scale works", "/methodology#scale", "What 4, 7 and 9 mean"),
   ("The agents", "/agents", "The crew that runs the engine"),
   ("Sealed calls", "/sealed-calls", "Graded before the outcome"),
   ("Pricing", "/pricing", "Free for athletes"),
 ]),
 ("For teams", "/coaches", [
   ("Coaches & programs", "/coaches", "Find players who fit"),
   ("Scouts & franchises", "/franchises", "A second read on every prospect"),
   ("Platforms & API", "/fc-iq-api", "The grade inside your product"),
   ("See the demo", "/demo", "A guided look at the product"),
 ]),
]
FOOTER_COLS = [
 ("Athletes", [("Get your grade","/#grade"),("The leaderboard","/leaderboard"),("Football","/sports/football"),("Basketball","/sports/basketball"),("All sports","/sports")]),
 ("Intelligence", [("How the read works","/methodology"),("How the scale works","/methodology#scale"),("The agents","/agents"),("Sealed calls","/sealed-calls"),("2026 NBA Draft call","/nba-draft")]),
 ("Teams", [("Coaches & programs","/coaches"),("Scouts & franchises","/franchises"),("Platforms & API","/fc-iq-api"),("See the demo","/demo"),("Pricing","/pricing")]),
 ("Company", [("About","/about"),("LOVB case study","/lovb"),("Log in","/login")]),
]
def footer():
    cols=''.join('<div class="fcft-col"><div class="fcft-h">%s</div>%s</div>'%(h,''.join('<a href="%s">%s</a>'%(u,esc(t)) for t,u in items)) for h,items in FOOTER_COLS)
    return ('<div class="fcft-in"><div class="fcft-brand"><a class="fcft-logo" href="/"><i>Field</i><b>Check</b><em>IQ</em></a>'
            '<p>Every athlete, every sport, graded against the greatest to ever play.</p></div>'+cols+'</div>'
            '<div class="fcft-bot">&copy; 2026 ThinkDifferent Holdings &middot; FieldCheck IQ &middot; Free for athletes. No grade for sale.</div>')
FOOTER_CSS = """
footer.fcft{position:relative;z-index:1;border-top:1px solid rgba(212,162,76,.14);background:#0A0908;margin-top:40px;padding:48px 30px 28px;font-family:'Inter',system-ui,sans-serif}
.fcft-in{max-width:1180px;margin:0 auto;display:grid;grid-template-columns:1.4fr repeat(4,1fr);gap:28px}
.fcft-logo{font-family:'Playfair Display','Cormorant Garamond',Georgia,serif;font-size:24px;color:#F5F1E8;text-decoration:none;line-height:1}
.fcft-logo i{font-weight:500}.fcft-logo b{font-weight:600}.fcft-logo em{color:#D4A24C;font-size:.5em;margin-left:2px;vertical-align:.35em}
.fcft-brand p{font-size:13.5px;line-height:1.6;color:rgba(245,241,232,.55);margin:12px 0 0;max-width:260px}
.fcft-h{font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:2px;text-transform:uppercase;color:#D4A24C;margin-bottom:12px}
.fcft-col a{display:block;font-size:13.5px;color:rgba(245,241,232,.66);text-decoration:none;padding:4px 0}
.fcft-col a:hover{color:#D4A24C}
.fcft-bot{max-width:1180px;margin:34px auto 0;padding-top:18px;border-top:1px solid rgba(212,162,76,.1);font-family:'JetBrains Mono',monospace;font-size:9.5px;letter-spacing:1.4px;text-transform:uppercase;color:rgba(245,241,232,.38)}
@media(max-width:820px){.fcft-in{grid-template-columns:1fr 1fr}.fcft-brand{grid-column:1/-1}}
"""
def esc(s): return s.replace("&","&amp;")
def markup(home=False):
    out=['<div class="fctn-menus">']
    for i,(label,href,items) in enumerate(MENUS):
        out.append(f'<div class="fctn-m"><a class="fctn-top" href="{href}" aria-haspopup="true" aria-expanded="false">{esc(label)}<span class="fctn-c" aria-hidden="true">▾</span></a><div class="fctn-dd" role="menu">')
        for (t,h,s) in items:
            sub=f'<span class="fctn-s">{esc(s)}</span>' if s else ''
            out.append(f'<a role="menuitem" href="{h}"><span class="fctn-t">{esc(t)}</span>{sub}</a>')
        out.append('</div></div>')
    out.append('</div>')
    grade_href = '#srch' if home else '/#grade'
    out.append(f'<div class="fctn-right"><a class="fctn-login" href="/login" data-fc-auth>Log in</a><a class="fctn-cta" href="{grade_href}" data-fctn-grade>Get your grade</a></div>')
    return ''.join(out)

CSS = r"""
.fctn{position:relative;z-index:60;display:flex;align-items:center;justify-content:space-between;gap:18px;padding:0 30px;height:57.6px;box-sizing:border-box}
.fctn a{text-decoration:none;line-height:normal}
.fctn-menus{display:flex;align-items:center;gap:26px}
.fctn-m{position:relative}
.fctn-top{font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:500;letter-spacing:2px;text-transform:uppercase;color:rgba(245,241,232,.66);transition:color .18s ease;display:inline-flex;align-items:center;padding:6px 0;white-space:nowrap}
.fctn-top:hover,.fctn-m:focus-within .fctn-top,.fctn-m.open .fctn-top{color:#D4A24C}
.fctn-c{font-size:8px;margin-left:6px;opacity:.55}
.fctn-dd{position:absolute;top:calc(100% + 10px);left:-18px;min-width:270px;background:#13110E;border:1px solid rgba(212,162,76,.22);border-radius:12px;padding:8px;box-shadow:0 24px 70px -24px rgba(0,0,0,.92);opacity:0;visibility:hidden;transform:translateY(-4px);transition:opacity .16s ease,transform .16s ease,visibility .16s}
.fctn-dd::before{content:"";position:absolute;left:0;right:0;top:-12px;height:12px}
.fctn-m.open .fctn-dd{opacity:1;visibility:visible;transform:none}
@media (hover:hover){.fctn-m:hover .fctn-dd{opacity:1;visibility:visible;transform:none}}
.fctn-dd a{display:block;padding:9px 12px;border-radius:8px;transition:background .12s ease}
.fctn-dd a:hover,.fctn-dd a:focus{background:rgba(212,162,76,.09);outline:none}
.fctn-t{display:block;font-family:'Playfair Display','Cormorant Garamond',Georgia,serif;font-size:16px;color:#F5F1E8;line-height:1.25}
.fctn-s{display:block;font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:1.2px;text-transform:uppercase;color:rgba(245,241,232,.45);margin-top:3px}
.fctn-right{display:flex;align-items:center;gap:22px}
.fctn-login{font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:500;letter-spacing:2px;text-transform:uppercase;color:rgba(245,241,232,.58);transition:color .18s ease;white-space:nowrap}
.fctn-login:hover{color:#D4A24C}
.fctn-cta{font-family:'JetBrains Mono',monospace;font-size:10.5px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#0A0908;background:#D4A24C;border-radius:3px;padding:10px 16px;white-space:nowrap;transition:background .15s ease}
.fctn-cta:hover{background:#EEC067}
@media (max-width:760px){
 .fctn{padding:0 12px;gap:8px;height:48px}
 .fctn-menus{gap:12px}
 .fctn-top{font-size:9px;letter-spacing:1.1px}
 .fctn-c{display:none}
 .fctn-login{display:none}
 .fctn-cta{font-size:8.5px;letter-spacing:1px;padding:8px 9px}
 .fctn-dd{position:fixed;left:12px;right:12px;top:52px;min-width:0}
}
@media (max-width:370px){.fctn-menus{gap:9px}.fctn-top{font-size:8.5px;letter-spacing:.8px}.fctn-cta{padding:7px 7px;letter-spacing:.6px}}
"""
JS = r"""
(function(){var bars=document.querySelectorAll('.fctn');if(!bars.length)return;
var touch=window.matchMedia&&!window.matchMedia('(hover:hover)').matches;
function closeAll(ex){document.querySelectorAll('.fctn-m.open').forEach(function(m){if(m!==ex){m.classList.remove('open');var t=m.querySelector('.fctn-top');if(t)t.setAttribute('aria-expanded','false');}});}
document.querySelectorAll('.fctn-top').forEach(function(t){t.addEventListener('click',function(e){var m=t.parentNode;if(touch||e.detail===0){if(!m.classList.contains('open')){e.preventDefault();closeAll(m);m.classList.add('open');t.setAttribute('aria-expanded','true');}}});});
document.addEventListener('click',function(e){if(!e.target.closest||!e.target.closest('.fctn-m'))closeAll();});
document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll();});
document.querySelectorAll('[data-fctn-grade]').forEach(function(a){a.addEventListener('click',function(e){var s=document.getElementById('srch');if(s){e.preventDefault();s.focus();s.scrollIntoView({block:'center',behavior:'smooth'});}});});
if(location.hash==='#grade'){var s=document.getElementById('srch');if(s)setTimeout(function(){s.focus();},50);}
})();
"""
