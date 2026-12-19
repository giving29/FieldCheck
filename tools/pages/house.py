"""House page shell for FieldCheck IQ: same fonts, colors and rhythm as the home page.
Every generated page = head + shared top bar (fc-topnav.js) + body + shared footer."""
import html as _h
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=JetBrains+Mono:wght@400;500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'
CSS = r"""
:root{--bg:#0A0908;--soft:#13110E;--gold:#D4A24C;--gold-hi:#EEC067;--cream:#F5F1E8;--t2:rgba(245,241,232,.74);--muted:rgba(245,241,232,.55);--faint:rgba(245,241,232,.38);--line:rgba(212,162,76,.22);--rule:rgba(212,162,76,.1);--green:#9DBE92}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--cream)}
body{font-family:'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased;line-height:1.6}
body::before{content:"";position:fixed;inset:0;pointer-events:none;background:radial-gradient(760px 520px at 50% 12%,rgba(212,162,76,.07),transparent 70%);z-index:0}
a{color:var(--gold)}
.wrap{position:relative;z-index:1;max-width:980px;margin:0 auto;padding:64px 24px 40px}
.eyebrow{font-family:'JetBrains Mono',monospace;font-size:10.5px;font-weight:500;letter-spacing:2.5px;text-transform:uppercase;color:var(--gold);opacity:.82;text-align:center}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:clamp(38px,6vw,60px);letter-spacing:-1px;line-height:1.05;text-align:center;margin:16px 0 14px}
h1 em,h3 em,.big em{color:var(--gold);font-style:italic;font-weight:500}
.lede{font-family:'Playfair Display',Georgia,serif;font-size:clamp(16px,2vw,19px);color:var(--t2);text-align:center;max-width:660px;margin:0 auto;line-height:1.55}
h2{font-family:'JetBrains Mono',monospace;font-size:10.5px;font-weight:500;letter-spacing:2.2px;text-transform:uppercase;color:var(--gold);margin:64px 0 10px;display:flex;align-items:center;gap:10px}
h2::before{content:"";width:18px;height:1px;background:var(--gold)}
h3{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:clamp(24px,3vw,30px);letter-spacing:-.4px;line-height:1.2;margin:0 0 12px}
p{color:var(--t2);font-size:15.5px;margin:0 0 14px;max-width:720px}
.grid{display:grid;gap:14px;grid-template-columns:repeat(3,1fr);margin-top:18px}
.grid.g2{grid-template-columns:repeat(2,1fr)}.grid.g4{grid-template-columns:repeat(4,1fr)}
.card{border:1px solid var(--line);border-radius:14px;padding:20px;background:var(--soft);display:block;text-decoration:none;color:inherit}
a.card:hover{border-color:rgba(212,162,76,.5)}
.card b,.card .t{display:block;font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:18px;color:var(--cream);margin-bottom:6px;line-height:1.25}
.card span,.card .d{display:block;font-size:13.5px;line-height:1.55;color:rgba(245,241,232,.66)}
.tag{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:1.5px;text-transform:uppercase;border:1px solid var(--gold);color:var(--gold);border-radius:4px;padding:2px 6px;margin-bottom:10px}
.tag.soon{border-color:var(--faint);color:var(--muted)}
.num{font-family:'Playfair Display',Georgia,serif;font-size:34px;font-weight:600;color:var(--gold);line-height:1}
.lab{font-family:'JetBrains Mono',monospace;font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:var(--muted);margin-top:8px}
table{width:100%;border-collapse:collapse;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:var(--soft);margin-top:18px}
th{font-family:'JetBrains Mono',monospace;font-size:9px;font-weight:500;letter-spacing:1.6px;text-transform:uppercase;color:var(--faint);text-align:left;padding:13px 16px;border-bottom:1px solid var(--line)}
td{padding:14px 16px;border-bottom:1px solid var(--rule);font-size:14px;vertical-align:top;color:var(--t2)}
tr:last-child td{border-bottom:0}
td.n{font-family:'Playfair Display',Georgia,serif;font-size:17px;color:var(--cream)}
td.g{font-family:'Playfair Display',Georgia,serif;font-size:19px;color:var(--gold);white-space:nowrap}
.note{border-left:2px solid var(--gold);padding:4px 0 4px 18px;margin-top:20px;color:var(--t2);font-size:14.5px;line-height:1.65;max-width:760px}
.ctas{margin:56px 0 10px;text-align:center}
.cta{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:10.5px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#0A0908;background:var(--gold);border-radius:3px;padding:12px 18px;text-decoration:none}
.cta:hover{background:var(--gold-hi)}
.sec{font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:1.8px;text-transform:uppercase;color:var(--muted);margin-left:18px;text-decoration:none}
.sec:hover{color:var(--gold)}
.code{font-family:'JetBrains Mono',monospace;font-size:12px;line-height:1.6;background:#0E0C0A;border:1px solid var(--line);border-radius:12px;padding:18px;overflow:auto;color:#E8DCC4;white-space:pre;margin-top:14px}
ul.clean{list-style:none;padding:0;margin:14px 0 0}
ul.clean li{padding:9px 0;border-bottom:1px solid var(--rule);color:var(--t2);font-size:14.5px}
ul.clean li b{color:var(--cream);font-weight:500}
@media(max-width:820px){.grid,.grid.g4{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.wrap{padding:40px 16px 30px}.grid,.grid.g2,.grid.g4{grid-template-columns:1fr}.sec{display:block;margin:16px 0 0}td,th{padding:11px 10px}.hide-sm{display:none}}
"""
def page(title, desc, body, extra_css=''):
    e=_h.escape
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary">
{FONTS}
<style>{CSS}{extra_css}</style>
</head>
<body>
<script src="/fc-topnav.js" data-footer="1"></script>
<main class="wrap">
{body}
</main>
</body>
</html>
'''
