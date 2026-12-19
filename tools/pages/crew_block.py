"""Canonical agent crew block in the house palette; replaces FC-AGENTS:START..END on audience pages."""
import html, re, sys
CREW=[('Coverage agent',1,'Reads the public record across independent sources and shows a provisional grade before an athlete ever signs up.'),
('Verdict agent',1,'Grades the eight facets against the greatest to ever play the position, with the evidence shown.'),
('Scout copilot',1,'Filters the field, compares players side by side and finds true comparables by shape.'),
('Development coach',1,'The one or two facets that move the number most, and a re-grade when the work shows on film.'),
('Recruiting agent',1,'Matches athletes to programs on position, scheme and track record, and explains why.'),
('Messenger',1,'Drafts a grounded note, player to coach or coach to player. Drafts only; a person sends.'),
('Ledger keeper',1,'Seals calls before the outcome and publishes how they land. First batch: six of six.'),
('Film agent',0,'Will grade uploaded clips, move only the facets they show and build the reel.')]
def block():
    cards=''.join(f'<div style="border:1px solid rgba(212,162,76,.22);border-radius:14px;padding:18px;background:#13110E"><div style="display:inline-block;font-family:\'JetBrains Mono\',monospace;font-size:8.5px;letter-spacing:1.5px;text-transform:uppercase;border:1px solid {"#D4A24C" if live else "rgba(245,241,232,.38)"};color:{"#D4A24C" if live else "rgba(245,241,232,.55)"};border-radius:4px;padding:2px 6px;margin-bottom:10px">{"Runs today" if live else "Coming"}</div><div style="font-family:\'Playfair Display\',Georgia,serif;font-size:18px;color:#F5F1E8;margin-bottom:6px">{n}</div><div style="font-size:13.5px;line-height:1.55;color:rgba(245,241,232,.66)">{html.escape(d)}</div></div>' for n,live,d in CREW)
    return f'''<!-- FC-AGENTS:START -->
<section id="agents" aria-labelledby="agentsh" style="padding:56px 0;color:#F5F1E8">
  <div style="max-width:1120px;margin:0 auto;padding:0 20px">
    <div style="font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:2.2px;text-transform:uppercase;color:#D4A24C">AI-native &middot; agents at work</div>
    <h2 id="agentsh" style="font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:clamp(28px,4vw,40px);line-height:1.1;margin:10px 0 10px;color:#F5F1E8">A crew of AI agents, each with one job.</h2>
    <p style="max-width:720px;color:rgba(245,241,232,.74);font-size:16px;line-height:1.6;margin:0 0 24px;font-family:'Inter',system-ui,sans-serif">FieldCheck IQ isn't one model behind a search box. It's a crew of agents working from the same grade, so every athlete gets a full read, not just the few already ranked. <a href="/agents" style="color:#D4A24C">Meet the agents &rarr;</a></p>
    <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;font-family:'Inter',system-ui,sans-serif">{cards}</div>
    <p style="margin:20px 0 0;color:rgba(245,241,232,.6);font-size:14px;font-family:'Inter',system-ui,sans-serif">Humans decide; agents read, suggest and keep score. Minors stay private. No grade for sale.</p>
  </div>
</section>
<!-- FC-AGENTS:END -->'''
for p in sys.argv[1:]:
    s=open(p).read()
    s=re.sub(r'<!-- FC-AGENTS:START -->.*?<!-- FC-AGENTS:END -->', lambda m: block(), s, flags=re.S)
    open(p,'w').write(s); print('crew', p)
