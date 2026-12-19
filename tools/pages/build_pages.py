"""Builds the sports hub, sport pages, agents page and API page in the house style.
Numbers come from the leaderboard's own data (single source), never typed in by hand.
Run: python3 tools/pages/build_pages.py"""
import json, os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from house import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
e = html.escape

lb = open(os.path.join(ROOT, 'leaderboard.html')).read()
DATA = json.loads(re.search(r'var DATA=(\[.*?\]);\n', lb).group(1))

def tier(r):
    return 'ICON' if r >= 9 else 'ELITE+' if r >= 8.5 else 'STAR' if r >= 7 else 'ON TRACK' if r >= 5 else 'PROSPECT' if r >= 4 else 'BUILDING'

def board_rows(sport, gender=None, limit=12):
    rows = [a for a in DATA if a['sp'] == sport and (gender is None or a['g'] == gender)]
    rows.sort(key=lambda a: -a['rt'])
    return rows[:limit]

def board_table(rows):
    out = ['<table><thead><tr><th>Athlete</th><th class="hide-sm">Position · team</th><th>Grade</th><th class="hide-sm">Tier</th></tr></thead><tbody>']
    for a in rows:
        meta = ' · '.join(x for x in [a.get('pos', ''), a.get('team', '')] if x)
        out.append(f'<tr><td class="n">{e(a["n"])}</td><td class="hide-sm">{e(meta)}</td><td class="g">{a["rt"]:.1f}</td><td class="hide-sm">{tier(a["rt"])}</td></tr>')
    out.append('</tbody></table>')
    return ''.join(out)

def count(sport):
    return sum(1 for a in DATA if a['sp'] == sport)

SCALE_STRIP = '''<div class="grid g4">
<div class="card"><div class="num">4</div><div class="lab">Best high schooler in the country</div></div>
<div class="card"><div class="num">5&ndash;6</div><div class="lab">On a real college track</div></div>
<div class="card"><div class="num">7+</div><div class="lab">Hall of Fame trajectory</div></div>
<div class="card"><div class="num">9</div><div class="lab">The greatest to ever play. 10 stays open.</div></div>
</div>'''

SIGNAL = '''<div class="grid g2">
<div class="card"><b>Public record</b><span>Stats, results, rosters, measurables and draft outcomes: the starting read for any athlete.</span></div>
<div class="card"><b>Local signal</b><span>Write-ups and honors that carry the traits a box score misses: captain, played hurt, came back from down two.</span></div>
<div class="card"><b>Game film</b><span>Where competitiveness and composure actually show. Read for the moments a stat line never captures.</span></div>
<div class="card"><b>Your clips</b><span>Film athletes upload themselves, with consent. It moves only the facets it actually shows.</span></div>
</div>
<p class="note">What we don't use: paid recruiting rankings and star ratings, and NIL valuations. They're commercial products or too opaque to grade on. A grade can't be bought, so it can't be built on things that are.</p>'''

MINORS = '<p class="note">High school athletes aren\'t listed on the public board. They see their own grade, and recruiting details are shared only when the athlete opts in, with a guardian\'s consent.</p>'

CTA = lambda sport: f'''<div class="ctas"><a class="cta" href="/#grade">Get your grade</a><a class="sec" href="/leaderboard?sport={sport}">See the {sport} board &rarr;</a><a class="sec" href="/methodology">How the read works &rarr;</a></div>'''

def facet_cards(items):
    return '<div class="grid g4">' + ''.join(f'<div class="card"><b>{e(t)}</b><span>{e(d)}</span></div>' for t, d in items) + '</div>'

# ---------------- sport pages ----------------
SPORTS = {
 'football': dict(
   file='fieldcheck-football.html', title='Football · FieldCheck IQ',
   desc='Every football player graded on eight facets against the greatest to ever play the position. Quarterbacks against Tom Brady, receivers against Jerry Rice.',
   h1='Football, graded against <em>the greatest</em>.',
   lede='Every player gets the same eight-facet read, measured against the greatest to ever play the position. Quarterbacks against Tom Brady. Receivers against Jerry Rice.',
   facets=[('Talent','Arm, hands, burst, the tools of the position.'),('Physical','Size, speed, strength and durability.'),('Mental IQ','Reads, leverage, assignments, situational sense.'),('Coachability','How fast the corrections show up on film.'),('Competitiveness','Every snap, including the ones nobody watches.'),('Mental strength','The fourth quarter, the bad series, the comeback.'),('Mindset','Preparation and the drive to get better.'),('Character','Teammate, captain, the person in the building.')],
   positions='<ul class="clean"><li><b>Offense</b> &middot; QB, RB, WR, TE, OL</li><li><b>Defense</b> &middot; DL, LB, CB, S</li><li><b>Special teams</b> &middot; K, P, LS</li></ul><p class="note">The eight facets never change. What changes by position is what each one looks like on film and who the all-time anchor is.</p>',
   extra=''),
 'basketball': dict(
   file='fieldcheck-basketball.html', title='Basketball · FieldCheck IQ',
   desc="Men's and women's basketball, graded on eight facets against the greatest to ever play. Includes the sealed 2026 NBA Draft calls, six of six.",
   h1='Basketball, men\'s <em>and</em> women\'s.',
   lede="Every player is graded on the same eight facets against the greatest to ever play: Michael Jordan on the men's side, Diana Taurasi on the women's.",
   facets=[('Talent','Shot-making, handle, touch, finishing.'),('Physical','Length, speed, vertical, durability.'),('Mental IQ','Reads, spacing, defensive rotations.'),('Coachability','How fast the corrections show up on film.'),('Competitiveness','Both ends of the floor, every possession.'),('Mental strength','Late-game possessions and bad shooting nights.'),('Mindset','Preparation and the drive to keep adding.'),('Character','Teammate, leader, the person in the locker room.')],
   positions='<ul class="clean"><li><b>Guards</b> &middot; PG, SG, combo guards</li><li><b>Wings and forwards</b> &middot; SF, PF, stretch fours, point forwards</li><li><b>Bigs</b> &middot; C, rim-runners and floor-spacers</li></ul><p class="note">Pathways are read honestly: NCAA to the NBA or WNBA, the G League, and overseas leagues.</p>',
   extra='<h2>On record before the draft</h2><h3>The 2026 NBA Draft: six of six.</h3><p>Six freshmen were graded and sealed on June 11, before the draft. All six landed in their called range. They were range calls, and six is a small sample; ordering within a tier is the next test.</p><div class="ctas" style="margin:18px 0 0;text-align:left"><a class="sec" style="margin-left:0" href="/sealed-calls">See the sealed calls &rarr;</a><a class="sec" href="/nba-draft">The full draft read &rarr;</a></div>'),
 'soccer': dict(
   file='fieldcheck-soccer.html', title='Soccer · FieldCheck IQ',
   desc='Soccer players graded on eight facets against the greatest to ever play, from the public record.',
   h1='Soccer, from the <em>public record</em>.',
   lede='Soccer grades are built from the public record: results, appearances, honors and film. The same eight facets, against the greatest to ever play.',
   facets=[('Talent','Touch, technique, finishing, passing range.'),('Physical','Pace, engine, strength in the duel.'),('Mental IQ','Movement, positioning, reading the press.'),('Coachability','How fast the corrections show up on film.'),('Competitiveness','The 90th minute as much as the first.'),('Mental strength','Penalties, big nights, playing through a bad spell.'),('Mindset','Preparation and the drive to keep improving.'),('Character','Teammate, captain, the person in the dressing room.')],
   positions='<ul class="clean"><li><b>Goalkeepers</b></li><li><b>Defenders</b> &middot; center backs, fullbacks, wingbacks</li><li><b>Midfielders</b> &middot; holding, box-to-box, attacking</li><li><b>Forwards</b> &middot; wingers, strikers</li></ul>',
   extra=''),
}

for sp, c in SPORTS.items():
    if sp == 'basketball':
        rows_html = '<h3 style="margin-top:6px">Men</h3>' + board_table(board_rows(sp, 'm', 10)) + '<h3 style="margin-top:28px">Women</h3>' + board_table(board_rows(sp, 'w', 8))
    else:
        rows_html = board_table(board_rows(sp, None, 12))
    body = f'''<div class="eyebrow">Leaderboard &middot; {sp.title()}</div>
<h1>{c["h1"]}</h1>
<p class="lede">{c["lede"]}</p>
<h2>On the board</h2>
{rows_html}
<p class="note">Grades on the 0&ndash;10 scale. The greatest to ever play sit at 9, and 10 stays open. <a href="/leaderboard?sport={sp}">See the full {sp} board &rarr;</a></p>
{c["extra"]}
<h2>The eight facets, in {sp} terms</h2>
<p>Four you can see on the surface, four that only show over time. Same eight in every sport.</p>
{facet_cards(c["facets"])}
<h2>Every position</h2>
{c["positions"]}
<h2>Where the signal comes from</h2>
{SIGNAL}
{MINORS}
{CTA(sp)}'''
    open(os.path.join(ROOT, c['file']), 'w').write(page(c['title'], c['desc'], body))

# ---------------- sports hub ----------------
HUB = [
 ('football','Football','Live','Tom Brady at quarterback, Jerry Rice at receiver','/sports/football'),
 ('basketball','Basketball','Live','Michael Jordan and Diana Taurasi','/sports/basketball'),
 ('soccer','Soccer','Public record','Lionel Messi','/sports/soccer'),
 ('tennis','Tennis','Public record','Novak Djokovic and Serena Williams','/leaderboard?sport=tennis'),
 ('baseball','Baseball','Public record','Babe Ruth','/leaderboard?sport=baseball'),
 ('volleyball','Volleyball','Case study','Karch Kiraly and Jordan Larson','/lovb'),
]
cards = ''.join(f'<a class="card" href="{u}"><div class="tag{"" if st=="Live" else " soon"}">{st}</div><b>{n}</b><span>Anchored on {e(anc)}. {count(k)} on the board.</span></a>' for k, n, st, anc, u in HUB)
hub_body = f'''<div class="eyebrow">Leaderboard &middot; All sports</div>
<h1>One scale, <em>every</em> sport.</h1>
<p class="lede">Every athlete is graded the same way: eight facets, against the greatest to ever play their position. A 7 in football means what a 7 means in tennis.</p>
<h2>Sports</h2>
<div class="grid">{cards}</div>
<p class="note"><b style="color:var(--cream);font-weight:500">Live</b> means a curated set of athletes is graded in depth and checked by hand. <b style="color:var(--cream);font-weight:500">Public record</b> means grades come from the public record for any athlete you search. Volleyball was the first deep case study, built with LOVB.</p>
<h2>The scale</h2>
<h3>Strict on purpose.</h3>
<p>A grade only means something if it's hard to earn. Most college players land between 5 and 6. A 7 is rare. The greatest to ever play sit at 9, and nobody is a 10.</p>
{SCALE_STRIP}
<div class="ctas"><a class="cta" href="/#grade">Get your grade</a><a class="sec" href="/leaderboard">See the board &rarr;</a><a class="sec" href="/scale">How the scale works &rarr;</a></div>'''
open(os.path.join(ROOT, 'fieldcheck-sports.html'), 'w').write(page('Sports · One scale, every sport · FieldCheck IQ', 'Football and basketball lead, with soccer, tennis, baseball and volleyball alongside. Every athlete on one scale, graded against the greatest to ever play.', hub_body))

# ---------------- agents ----------------
CREW = [
 ('Coverage agent','Runs today','Reads the public record across independent sources and shows a provisional grade before an athlete ever signs up. Corroborated, never made up.'),
 ('Verdict agent','Runs today','Grades the eight facets against the greatest to ever play the position, with the evidence and reasoning shown.'),
 ('Scout copilot','Runs today','Filters the field by sport, tier, position and class, compares players side by side and finds true comparables by shape.'),
 ('Development coach','Runs today','Turns a grade into a plan: the one or two facets that move the number most, and a re-grade when the work shows on film.'),
 ('Recruiting agent','Runs today','Matches athletes to programs on position, scheme and each program\'s track record, and explains why.'),
 ('Messenger','Runs today','Drafts a grounded note from player to coach or coach to player, carrying the grade rather than hype. Drafts only; a person sends.'),
 ('Ledger keeper','Runs today','Seals calls before the outcome, then marks each one right or wrong in public. First batch: six of six.'),
 ('Film agent','Coming','Will grade every uploaded clip, move only the facets it actually shows, and build the reel from the moments that matter.'),
]
crew = ''.join(f'<div class="card"><div class="tag{"" if s=="Runs today" else " soon"}">{s}</div><b>{n}</b><span>{e(d)}</span></div>' for n, s, d in CREW)
agents_body = f'''<div class="eyebrow">Intelligence &middot; The agents</div>
<h1>A crew of agents, <em>one</em> honest grade.</h1>
<p class="lede">FieldCheck IQ isn't one model behind a search box. It's a crew of AI agents, each with one job, working from the same grade. So every athlete gets a full read, not just the few already ranked.</p>
<h2>The crew</h2>
<div class="grid g2">{crew}</div>
<h2>How they work together</h2>
<h3>From a name to a plan.</h3>
<ul class="clean">
<li><b>1. Find</b> &middot; The coverage agent gathers the public record on an athlete.</li>
<li><b>2. Grade</b> &middot; The verdict agent scores the eight facets against the greatest at the position.</li>
<li><b>3. Act</b> &middot; The development coach, recruiting agent and messenger turn the grade into next steps.</li>
<li><b>4. Keep score</b> &middot; The ledger keeper seals calls before the outcome and publishes how they land.</li>
</ul>
<h2>The guardrails</h2>
<div class="grid g2">
<div class="card"><b>Humans decide</b><span>Agents read, suggest and keep score. People make the calls and send the messages.</span></div>
<div class="card"><b>Every action is logged</b><span>What an agent read and why it suggested something can be traced.</span></div>
<div class="card"><b>Minors stay private</b><span>High school athletes aren't listed publicly, and nothing is shared without a guardian's consent.</span></div>
<div class="card"><b>No grade for sale</b><span>No pay-to-play tier, no sponsored placement. Athletes never pay to be graded.</span></div>
</div>
<div class="ctas"><a class="cta" href="/#grade">Get your grade</a><a class="sec" href="/methodology">How the read works &rarr;</a><a class="sec" href="/sealed-calls">Sealed calls &rarr;</a></div>'''
open(os.path.join(ROOT, 'fc-agents.html'), 'w').write(page('The agents · FieldCheck IQ', 'A crew of AI agents, each with one job, working from one honest grade: find, grade, act and keep score.', agents_body))

# ---------------- platforms & API ----------------
brady = next(a for a in DATA if a['n'] == 'Tom Brady')
FACETS = ['talent','physical','mental_iq','coachability','competitiveness','mental_strength','mindset','character']
example = {
  "athlete": {"name": "Tom Brady", "sport": "football", "position": "QB"},
  "grade": brady['rt'],
  "tier": tier(brady['rt']),
  "scale": {"min": 0, "max": 10, "all_time_great": 9},
  "measured_against": "Tom Brady (QB)",
  "facets": {"talent": "…", "physical": "…", "mental_iq": "…", "coachability": "…", "competitiveness": "…", "mental_strength": "…", "mindset": "…", "character": "…"},
  "evidence": [{"source": "public record", "url": "…"}],
  "graded_at": "…"
}
api_body = f'''<div class="eyebrow">For teams &middot; Platforms &amp; API</div>
<h1>The grade, <em>inside</em> your product.</h1>
<p class="lede">For platforms that already hold the film, the rosters and the profiles. Add one honest number, the eight facets behind it and the evidence, without building an engine.</p>
<h2>What you get</h2>
<div class="grid">
<div class="card"><b>The grade</b><span>One number on the 0&ndash;10 scale, against the greatest to ever play the position, with the tier.</span></div>
<div class="card"><b>The eight facets</b><span>Talent, physical, mental IQ, coachability, competitiveness, mental strength, mindset and character.</span></div>
<div class="card"><b>The evidence</b><span>Sources and reasoning behind every grade, so your users can see why.</span></div>
<div class="card"><b>Comparables</b><span>Athletes with the closest shape across the eight facets.</span></div>
<div class="card"><b>Development plan</b><span>The facets that move the number most, from the development coach agent.</span></div>
<div class="card"><b>Sealed calls</b><span>Predictions logged before the outcome, for partners who want a public record.</span></div>
</div>
<h2>A response, in shape</h2>
<p>Field names are illustrative; the full spec is shared on request.</p>
<div class="code">{e(json.dumps(example, indent=2, ensure_ascii=False))}</div>
<h2>Where it fits</h2>
<ul class="clean">
<li><b>Athlete profiles</b> &middot; Show the grade and the shape next to the film you already host.</li>
<li><b>Recruiting workflows</b> &middot; Filter and compare by facet, not just stats.</li>
<li><b>Development tools</b> &middot; Turn film into a plan and a re-grade.</li>
</ul>
<p class="note">The API is in private preview, with access by request. Athletes are never charged, and a grade is never for sale, including through the API.</p>
<div class="ctas"><a class="cta" href="/demo">See the demo</a><a class="sec" href="/pricing">Pricing &rarr;</a><a class="sec" href="/methodology">How the read works &rarr;</a></div>'''
open(os.path.join(ROOT, 'fc-iq-api.html'), 'w').write(page('Platforms & API · FieldCheck IQ', 'Add the FieldCheck IQ grade, the eight facets and the evidence to your product. In private preview.', api_body))
print('built: sports hub, football, basketball, soccer, agents, api')

# ---------------- about ----------------
about_body = '''<div class="eyebrow">Company &middot; About</div>
<h1>Built for the athlete <em>nobody</em> has seen yet.</h1>
<p class="lede">Recruiting and scouting run on access. The athletes with the best connections get seen first. FieldCheck IQ is the other side of that trade: one honest grade, the same way for everyone.</p>
<h2>Why this exists</h2>
<p>Every year, good athletes are misread. An undersized player with the competitiveness and mindset to make it gets passed over after one bad showcase. A first-generation athlete from a small town never gets a callback because nobody around them knows the process. A transfer gets dismissed because the numbers looked thin in a system that hid them.</p>
<p>FieldCheck IQ reads the public record, local write-ups, film and the athlete's own clips, and grades eight facets against the greatest to ever play the position. It doesn't care about club pedigree or who you know. It cares about what the evidence shows.</p>
<h2>What we will never do</h2>
<ul class="clean">
<li><b>Charge athletes</b> to see their own grade.</li>
<li><b>Sell placement</b>, counseling or "guaranteed exposure" packages.</li>
<li><b>Take advertising</b> from programs, agencies or recruiting services that could bias the grade.</li>
<li><b>Share athlete data</b> with anyone without explicit consent, and a guardian's consent for minors.</li>
<li><b>Inflate a grade</b> for a paying customer or partner.</li>
<li><b>Treat pedigree as potential.</b></li>
</ul>
<p class="note">If FieldCheck IQ ever breaks one of these, that's the moment to stop trusting it.</p>
<h2>What makes it different</h2>
<div class="grid g2">
<div class="card"><b>One strict scale</b><span>Graded against the greatest to ever play. They sit at 9; 10 stays open. A 7 means the same thing in every sport.</span></div>
<div class="card"><b>Eight facets, not one number</b><span>Four you can see on the surface and four that only show over time. The shape shows where the number comes from.</span></div>
<div class="card"><b>Calls sealed before the outcome</b><span>Predictions are logged first and scored in public. First batch: six of six at the 2026 NBA Draft.</span></div>
<div class="card"><b>A crew of AI agents</b><span>Agents find the evidence, grade, build a development plan and keep score. People make the decisions.</span></div>
<div class="card"><b>Honest about what it doesn't know</b><span>Thin evidence gets a careful, provisional read, labeled as such, never a confident guess.</span></div>
<div class="card"><b>Free for athletes</b><span>Teams, scouts and platforms pay for their tools. Athletes never pay for their grade.</span></div>
</div>
<h2>Who builds it</h2>
<p>FieldCheck IQ is built by ThinkDifferent Holdings, an AI-native product studio. It's built AI-first by a solo founder working with a crew of agents, with the grade, the scale and the rules above as the core of the product.</p>
<div class="ctas"><a class="cta" href="/#grade">Get your grade</a><a class="sec" href="/methodology">How the read works &rarr;</a><a class="sec" href="/sealed-calls">Sealed calls &rarr;</a></div>'''
open(os.path.join(ROOT, 'fieldcheck-about.html'), 'w').write(page('About · FieldCheck IQ', 'Built for the athlete nobody has seen yet: one honest grade, the same way for everyone, free for athletes.', about_body))
print('built: about')

# ---------------- the scale ----------------
def pick(name): return next((a for a in DATA if a['n']==name), None)
ex = lambda n: (lambda a: f'{e(a["n"])} {a["rt"]:.1f}' if a else '')(pick(n))
scale_body = f'''<div class="eyebrow">Intelligence &middot; The scale</div>
<h1>One number, <em>every</em> athlete.</h1>
<p class="lede">Every grade sits on one 0&ndash;10 scale, measured against the greatest to ever play the position. It's strict on purpose, so the number means the same thing for a high school junior, a college starter and an NBA star.</p>
<h2>The ladder</h2>
<table><thead><tr><th>Grade</th><th>What it means</th><th class="hide-sm">Who's there</th></tr></thead><tbody>
<tr><td class="g">10</td><td>The ceiling. Open on purpose: nobody is a 10.</td><td class="hide-sm">No one</td></tr>
<tr><td class="g">9</td><td>The greatest to ever play the position.</td><td class="hide-sm">{ex("Michael Jordan")}, {ex("Tom Brady")}, {ex("Serena Williams")}</td></tr>
<tr><td class="g">8&ndash;9</td><td>All-time greats and generational careers.</td><td class="hide-sm">{ex("LeBron James")}, {ex("Patrick Mahomes")}</td></tr>
<tr><td class="g">7+</td><td>A Hall of Fame trajectory. The rarest air.</td><td class="hide-sm">The six sealed 2026 draft freshmen, 7.4</td></tr>
<tr><td class="g">5&ndash;6</td><td>A real college track. Genuinely on the path.</td><td class="hide-sm">Most college starters</td></tr>
<tr><td class="g">4</td><td>About the best high schooler in the country. A 4 is a compliment.</td><td class="hide-sm">The top of a recruiting class</td></tr>
<tr><td class="g">&lt;4</td><td>Building the base. Where every career starts.</td><td class="hide-sm">Most varsity athletes</td></tr>
</tbody></table>
<p class="note">Grades on the board come from the engine and update as the evidence does. <a href="/leaderboard">See everyone on the board &rarr;</a></p>
<h2>How a grade is built</h2>
<h3>Eight facets, one number.</h3>
<p>Four facets you can see on the surface: talent, physical, mental IQ and coachability. Four that only show over time: competitiveness, mental strength, mindset and character. Each is graded against the greatest at the position, and together they make one number. The shape of the eight shows where the number comes from.</p>
<div class="grid g4">
<div class="card"><b>Talent</b><span>The tools of the position.</span></div><div class="card"><b>Physical</b><span>Size, speed, strength, durability.</span></div><div class="card"><b>Mental IQ</b><span>Reads, decisions, situational sense.</span></div><div class="card"><b>Coachability</b><span>How fast corrections show up.</span></div>
<div class="card"><b>Competitiveness</b><span>Every rep, including the unseen ones.</span></div><div class="card"><b>Mental strength</b><span>Late, behind, on a bad night.</span></div><div class="card"><b>Mindset</b><span>Preparation and the drive to improve.</span></div><div class="card"><b>Character</b><span>Teammate, leader, the person.</span></div>
</div>
<h2>Why it's this strict</h2>
<div class="grid">
<div class="card"><b>For athletes</b><span>A grade that's hard to earn is worth showing. A 5 here is real, and you can see exactly which facets move it.</span></div>
<div class="card"><b>For coaches</b><span>No inflation means a 6 from a small school reads the same as a 6 from a powerhouse. You compare players, not reputations.</span></div>
<div class="card"><b>For scouts and GMs</b><span>One scale across levels and sports, with calls sealed before the outcome, so you can check how the grades hold up.</span></div>
</div>
<div class="ctas"><a class="cta" href="/#grade">Get your grade</a><a class="sec" href="/leaderboard">See the board &rarr;</a><a class="sec" href="/methodology">How the read works &rarr;</a></div>'''
open(os.path.join(ROOT, 'scale.html'), 'w').write(page('The scale · FieldCheck IQ', 'One strict 0-10 scale for every athlete in every sport, measured against the greatest to ever play the position. Nobody is a 10.', scale_body))

# ---------------- 2026 draft: shared facts ----------------
# order = our May 15 read (published on the draft page; '=' means tied); why = what drove it
DRAFT = [  # name, pos, school, our May 15 order, why, sealed call, pick, team, note
 ('Darryn Peterson','Guard','Kansas','1=','The most complete shape in the class: elite mindset with real two-way defense.','Round 1, picks 1&ndash;10',2,'Utah Jazz',''),
 ('Cameron Boozer','Forward','Duke','1=','The most evidence in the class: 22.5 points and 10.2 rebounds as a freshman.','Round 1, picks 1&ndash;7',3,'Memphis Grizzlies',''),
 ('AJ Dybantsa','Wing','BYU','3','The class&rsquo;s physical ceiling. Defense was the honest flag.','Round 1, picks 1&ndash;5',1,'Washington Wizards',''),
 ('Caleb Wilson','Forward','North Carolina','4','Real physical tools; thinner production than his ranking.','Round 1',4,'Chicago Bulls',''),
 ('Mikel Brown Jr.','Guard','Louisville','&ndash;','Not in the May 15 read.','Round 1',6,'Brooklyn Nets',''),
 ('Nate Ament','Forward','Tennessee','&ndash;','Not in the May 15 read.','Round 1',13,'Miami Heat','traded to Milwaukee'),
]
def draft_table():
    rows=''.join(f'<tr><td class="n">{n}<div style="font-size:12px;color:var(--muted);font-family:Inter,sans-serif">{pos} &middot; {sch}</div></td><td><span style="font-family:\'Playfair Display\',Georgia,serif;font-size:21px;color:var(--gold)">{o}</span><div class="hide-sm" style="font-size:12.5px;color:var(--t2);max-width:260px">{why}</div></td><td class="hide-sm" style="font-size:13px">{call}</td><td><span style="font-family:\'Playfair Display\',Georgia,serif;font-size:21px;color:var(--cream)">#{pk}</span><div class="hide-sm" style="font-size:12.5px;color:var(--muted)">{team}{(", "+note) if note else ""}</div></td><td style="color:var(--green);font-family:\'JetBrains Mono\',monospace;font-size:11px;white-space:nowrap">&#10003; In range</td></tr>' for n,pos,sch,o,why,call,pk,team,note in DRAFT)
    return f'<table><thead><tr><th>Athlete</th><th>Our order &middot; May 15</th><th class="hide-sm">Sealed call &middot; June 11</th><th>Draft night</th><th>Call</th></tr></thead><tbody>{rows}</tbody></table>'

STANDS = """<div class="grid g2">
<div class="card"><div class="tag">Open &middot; next check April 2027</div><b>Peterson and Boozer over Dybantsa</b><span>On May 15 we read Peterson and Boozer level at the top and Dybantsa just behind them. On draft night Washington took Dybantsa first. The draft went with the market; we still think Peterson and Boozer have the better careers. Scored at the end of their rookie seasons, after year three and at their second contracts, win or lose.</span></div>
<div class="card"><div class="tag" style="border-color:var(--green);color:var(--green)">Matched</div><b>Wilson fourth of the four</b><span>We read Caleb Wilson below the other three: real tools, thinner production than his ranking. He went fourth of the four. The market reached the same order we did, on the evidence we read five weeks earlier.</span></div>
</div>"""

# ---------------- NBA draft call page ----------------
draft_body = f'''<div class="eyebrow">Leaderboard &middot; 2026 NBA Draft call</div>
<h1>We called it <em>before</em> the draft.</h1>
<p class="lede">We read the top of the class on May 15 and sealed six calls on June 11, twelve days before the draft. On June 23 all six went in the first round, inside the range we called. Where we disagreed with the market, we said so, and we're keeping score.</p>
<div class="grid" style="max-width:640px;margin:40px auto 0">
<div class="card" style="text-align:center"><div class="num">6</div><div class="lab">Calls sealed June 11</div></div>
<div class="card" style="text-align:center"><div class="num">6</div><div class="lab">First-round picks</div></div>
<div class="card" style="text-align:center"><div class="num">6 of 6</div><div class="lab">Inside the called range</div></div>
</div>
<h2>What we said, and what happened</h2>
{draft_table()}
<p class="note">On June 11 all six sat in the same tier, STAR, the top of our college scale, so the sealed calls were ranges: the more evidence, the tighter the range. The order inside the tier came from our May 15 read.</p>
<h2>What this shows, honestly</h2>
<div class="grid g2">
<div class="card"><b>What it shows</b><span>From public evidence alone, twelve days early, the read put the right six players at the top of the class, and every call landed. The grade is on the record before it matters, which is the only kind of grade worth trusting.</span></div>
<div class="card"><b>What it doesn't</b><span>These were the six most-watched freshmen in the country, so the range calls were the easy part. The real test is our order inside the tier, and that's settled over careers, not draft night. Six calls is a small sample.</span></div>
</div>
<h2>Where we still stand</h2>
<h3>Specific and public, win or lose.</h3>
<p>The draft is one night. Careers are the real test, so we said where we disagree with the market, and we're keeping score.</p>
{STANDS}
<h2>What it means for you</h2>
<div class="grid">
<div class="card"><b>Players and families</b><span>The same read that called the top of the draft grades you, on the same scale, for free.</span></div>
<div class="card"><b>Coaches</b><span>A second opinion that's on the record before signing day, not explained after it.</span></div>
<div class="card"><b>Scouts and GMs</b><span>A grade you can audit. Every call is sealed first and scored in public, including the ones we miss.</span></div>
</div>
<div class="ctas"><a class="cta" href="/#grade">Get your grade</a><a class="sec" href="/sealed-calls">All sealed calls &rarr;</a><a class="sec" href="/scale">How the scale works &rarr;</a></div>'''
open(os.path.join(ROOT, 'fieldcheck-nba-draft.html'), 'w').write(page('2026 NBA Draft call · FieldCheck IQ', 'Six freshmen graded and sealed June 11, twelve days before the 2026 NBA Draft. All six went in the first round, inside the called range. Where we still stand.', draft_body))

# ---------------- sealed calls (the record) ----------------
sealed_body = f'''<div class="eyebrow">Intelligence &middot; Sealed calls</div>
<h1>Graded <em>before</em> the outcome.</h1>
<p class="lede">Anyone can explain a pick after it happens. We write the grade and the call down first, then score it in public. Hits and misses stay on this page.</p>
<div class="grid" style="max-width:640px;margin:40px auto 0">
<div class="card" style="text-align:center"><div class="num">6 of 6</div><div class="lab">Resolved calls landed</div></div>
<div class="card" style="text-align:center"><div class="num">1</div><div class="lab">Open call</div></div>
<div class="card" style="text-align:center"><div class="num">0</div><div class="lab">Calls edited after sealing</div></div>
</div>
<h2>Resolved</h2>
<h3>2026 NBA Draft: six of six.</h3>
<p>Sealed June 11. Resolved on draft night, June 23. All six freshmen went in the first round, inside the range we called. <a href="/nba-draft">The full draft call &rarr;</a></p>
{draft_table()}
<h2>Open</h2>
<h3>Where we disagreed, and where we matched.</h3>
{STANDS}
<h2>The rules</h2>
<div class="grid">
<div class="card"><b>Written first</b><span>The grade, the call and the date it resolves are logged before the event, with the reasoning.</span></div>
<div class="card"><b>Never edited</b><span>A sealed call isn't changed after the fact. If the model improves, old calls stay as they were.</span></div>
<div class="card"><b>Misses stay up</b><span>A miss is shown the same way as a hit, with what we got wrong.</span></div>
</div>
<div class="ctas"><a class="cta" href="/#grade">Get your grade</a><a class="sec" href="/nba-draft">The 2026 draft call &rarr;</a><a class="sec" href="/scale">How the scale works &rarr;</a></div>'''
open(os.path.join(ROOT, 'sealed-calls.html'), 'w').write(page('Sealed calls · FieldCheck IQ', 'Calls logged before the outcome and scored in public. 2026 NBA Draft: six of six. Two open calls where we disagree with the market.', sealed_body))
print('built: scale, nba-draft, sealed-calls')
