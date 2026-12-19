"""Bring older pages onto the house typography without touching their layout:
display faces (Anton, Bebas, Instrument Serif, Crimson Pro, Fraunces) become Playfair Display;
running text in Crimson Pro becomes Inter; italic is kept only for accent words.
Usage: python3 tools/pages/restyle.py page.html [page.html ...]"""
import re, sys
FONT_LINK = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">'
PF = "'Playfair Display',Georgia,serif"
ACCENT = re.compile(r'(\.italic|iq-italic|\bem\b|\bi\b|accent|\.it\b|\.em\b|gold)', re.I)

PF_INLINE = "Playfair Display,Georgia,serif"
def fix_decl(sel, body):
    pf = PF_INLINE if sel == 'inline' else PF
    fam = re.search(r'font-family\s*:\s*([^;]+)', body)
    if not fam:
        return body
    f = fam.group(1)
    def setfam(b, new):
        return b[:fam.start(1)] + new + b[fam.end(1):]
    if re.search(r"Anton|Bebas", f):
        body = setfam(body, pf)
        body = re.sub(r'text-transform\s*:\s*uppercase\s*;?', '', body)
        if re.search(r'font-weight\s*:', body):
            body = re.sub(r'font-weight\s*:\s*[^;]+', 'font-weight:500', body)
        else:
            body = body.rstrip().rstrip(';') + ';font-weight:500'
        return body
    if re.search(r"Instrument Serif|Crimson Pro|Fraunces", f):
        italic = re.search(r'font-style\s*:\s*italic', body)
        is_body = re.search(r'(^|,)\s*(html|body)\b', sel)
        if is_body:
            return setfam(body, "Inter,system-ui,sans-serif" if sel == 'inline' else "'Inter',system-ui,sans-serif")
        body = setfam(body, pf)
        if italic and not ACCENT.search(sel):
            body = re.sub(r'font-style\s*:\s*italic', 'font-style:normal', body)
        return body
    return body

def restyle_css(css):
    css = re.sub(r"(--[\w-]+\s*:\s*)'Fraunces'[^;]*", r"\1" + PF, css)
    return re.sub(r'([^{}]+)\{([^{}]*)\}', lambda m: m.group(1) + '{' + fix_decl(m.group(1), m.group(2)) + '}', css)

def run(path):
    s = open(path).read()
    s = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + restyle_css(m.group(2)) + m.group(3), s, flags=re.S)
    # inline styles
    def inl(m):
        b = fix_decl('inline', m.group(2))
        return m.group(1) + b + m.group(3)
    s = re.sub(r'(style=")([^"]*font-family[^"]*)(")', inl, s)
    if 'family=Playfair+Display' not in s:
        s = s.replace('</head>', FONT_LINK + '\n</head>', 1)
    open(path, 'w').write(s)

if __name__ == '__main__':
    for p in sys.argv[1:]:
        run(p); print('restyled', p)
