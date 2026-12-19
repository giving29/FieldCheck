"""Static crawl from the home page following _redirects like Netlify does; reports links
that 404, hit the catch-all (home), or land on a retired page."""
import os, re, sys
from urllib.parse import urlparse
R=[l.split() for l in open('_redirects') if l.strip() and not l.startswith('#')]
def resolve(path, depth=0):
    path=path.split('#')[0].split('?')[0] or '/'
    if path=='/': return 'index.html', None
    f=path.lstrip('/')
    forced=[r for r in R if r[0]==path and len(r)>2 and r[2].endswith('!')]
    if not forced:
        for cand in (f, f+'.html', f.rstrip('/')+'/index.html'):
            if os.path.isfile(cand): return cand, None
    for r in R:
        src,dst=r[0],r[1]; code=r[2] if len(r)>2 else '301'
        if src==path or (src.endswith('/*') and path.startswith(src[:-1])):
            if src=='/*': return 'index.html','CATCHALL'
            if code.startswith('3'):
                t,_=resolve(dst,depth+1) if depth<5 else (None,None); return t,'REDIRECT '+dst
            t=dst.lstrip('/')
            if os.path.isfile(t): return t,None
            return resolve(dst,depth+1) if depth<5 else (None,'LOOP')
    return None,'404'
seen={}; queue=[('index.html',0)]; problems=[]
nav=open('fc-topnav.js').read()
navlinks=set(re.findall(r'href=\\"(/[^"\\#?]*)',nav))
RETIRED={'/gems','/calibration','/diverge','/accuracy','/ledger','/accountability','/verdict','/track-record','/fieldcheck-gems.html'}
while queue:
    f,d=queue.pop(0)
    if f in seen or d>3: continue
    seen[f]=d
    s=open(f,errors='ignore').read()
    links=set(re.findall(r'href="(/[^"#?]*)',s))
    if 'fc-topnav.js' in s: links|=navlinks
    for L in sorted(links):
        if re.search(r'\.(css|js|png|jpg|svg|ico|xml|txt|webmanifest|json)$',L): continue
        t,note=resolve(L)
        if note in ('404','CATCHALL','LOOP') : problems.append((f,L,note))
        elif L.rstrip('/') in RETIRED: problems.append((f,L,'retired-link '+str(note)))
        if t and t.endswith('.html') and t not in seen: queue.append((t,d+1))
print('pages reached:',len(seen))
for p in problems: print(*p)
