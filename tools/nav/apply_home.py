"""Re-sync the home page's top bar and its CSS from tools/nav/menu.py (single source)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); import menu
p=os.path.join(os.path.dirname(__file__),'..','..','index.html'); s=open(p).read()
a=s.index('  /* three-menu top bar */\n'); b=s.index('</style>',a)
s=s[:a]+'  /* three-menu top bar */\n'+menu.CSS+s[b:]
n0=s.index('<nav class="fctn"'); n1=s.index('</nav>',n0)+6
s=s[:n0]+'<nav class="fctn" aria-label="Main">'+menu.markup(home=True)+'</nav>'+s[n1:]
open(p,'w').write(s); print('home nav synced')
