#!/usr/bin/env python3
"""Convertit une feuille d'exercices LaTeX (énoncé + corrigé) en données pour ATLAS.

Usage : python3 outils/tex2exos.py ENONCE.tex CORRIGE.tex ENONCE.pdf CORRIGE.pdf FEUILLE PREFIXE > sortie.yaml
  FEUILLE : identifiant de la feuille (f-t-02) ; PREFIXE : préfixe des exercices (t-02).
  Feuille sans corrigé : « - » à la place de CORRIGE.tex et de CORRIGE.pdf.
Les figures TikZ sont compilées en SVG dans documents/figures/ (nom = empreinte du code).
Les métadonnées (mots-clés, nœuds…) sont proposées par outils/meta_<PREFIXE>.py s'il existe, à relire."""
import re, sys, os, hashlib, subprocess, tempfile, json, importlib.util

# ------------------------------------------------------------------ lecture et macros
def lire(p):
    s = open(p, encoding='utf-8').read()
    # Variantes de mise en page : \par\needspace{…}\exoorig{…} et \partieorig{…} valent \exo et \partie
    # (le corps du document ne garde que les appels ; la définition \let\exoorig\exo du préambule reste intacte).
    m = re.search(r'^\\begin\{document\}', s, re.M)
    if m:
        i = m.start()
        corps = re.sub(r'\\par\s*\\[Nn]eedspace\*?\{[^{}]*\}\s*\\(exo|partie)orig\{', r'\\\1{', s[i:])
        corps = re.sub(r'\\(exo|partie)orig\{', r'\\\1{', corps)
        s = s[:i] + corps
        # Variables de boucle \foreach d'une figure qui portent le nom d'une macro du préambule (\foreach \R in …,
        # alors que \R vaut \mathbb{R}) : le développement des macros les détruirait. On les renomme dans la figure.
        def renommer(m):
            fig = m.group(0)
            # même chose pour \foreach \a/\R in … et pour une macro redéfinie localement (\def\R{1.6})
            noms = set(re.findall(r'\\foreach\s*\\([A-Za-z]+)', fig)) | set(re.findall(r'\\foreach\s*\\[A-Za-z]+\s*/\s*\\([A-Za-z]+)', fig))
            noms |= set(re.findall(r'\\def\s*\\([A-Za-z]+)', fig))
            for v in noms:
                # seules les variables qui sont aussi des macros du préambule ; \x reste \x (variable de plot)
                if not re.search(r'\\(?:(?:re)?newcommand\*?\s*\{?|def|DeclareMathOperator\*?\s*\{?)\\' + v + r'(?![A-Za-z])', s[:i]): continue
                fig = re.sub(r'\\' + v + r'(?![A-Za-z])', lambda _: '\\fv' + v, fig)
            return fig
        s = s[:i] + re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', renommer, s[i:], flags=re.S)
    return s

def accolade(s, i):
    """s[i] == '{' : renvoie l'indice juste après l'accolade fermante correspondante."""
    assert s[i] == '{', s[i:i+30]
    d = 0
    for j in range(i, len(s)):
        c = s[j]
        if c == '\\': continue
        if s[j-1] == '\\' and j > 0 and s[j-2:j] != '\\\\': continue
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: return j + 1
    raise ValueError('accolade non fermée : ' + s[i:i+60])

def arg(s, i):
    """Lit un argument {…} à partir de i (espaces sautés). Renvoie (contenu, fin)."""
    while i < len(s) and s[i] in ' \t\n': i += 1
    if i < len(s) and s[i] == '{':
        f = accolade(s, i); return s[i+1:f-1], f
    if i < len(s) and s[i] == '\\':
        m = re.match(r'\\[A-Za-z]+|\\.', s[i:]); return m.group(0), i + len(m.group(0))
    return s[i], i + 1

def sans_commentaires(t):
    return '\n'.join(re.sub(r'(?<!\\)%.*$', '', l) for l in t.split('\n'))

STRUCTURELLES = {'exo', 'partie', 'etoile', 'etoiles', 'etoilesss', 'etoilesv'}
def lire_macros(pre):
    M = {}
    # \providecommand (comme \ee dans les feuilles MPSI) ne définit que ce qui ne l'est pas encore
    for m in re.finditer(r'\\((?:re)?newcommand|providecommand)\*?\s*\{?\\([A-Za-z]+)\}?\s*(?:\[(\d)\])?', pre):
        if m.group(1) == 'providecommand' and m.group(2) in M: continue
        nom, n = m.group(2), int(m.group(3) or 0)
        i = m.end()
        while pre[i] in ' \n': i += 1
        if pre[i] != '{': continue
        f = accolade(pre, i)
        # corps employant des commandes internes (\dimen@, \@M… entre \makeatletter et \makeatother) :
        # mise en page LaTeX (ex. \renewcommand{\needspace} des feuilles L3 GT), sans objet sur le site
        if '@' in pre[i+1:f-1]: continue
        if nom not in STRUCTURELLES: M[nom] = (n, pre[i+1:f-1])
    # \DeclareMathOperator{\op}{…} et la forme étoilée (limites dessous), corps éventuellement composé
    # (\DeclareMathOperator*{\limsupens}{\overline{\lim}} des feuilles d'intégration)
    for m in re.finditer(r'\\DeclareMathOperator(\*?)\s*\{\\([A-Za-z]+)\}\s*\{', pre):
        f = accolade(pre, m.end() - 1); corps = pre[m.end():f-1]
        if re.fullmatch(r'[A-Za-z]+', corps): M[m.group(2)] = (0, (r'\operatorname*{%s}' if m.group(1) else r'\mathrm{%s}') % corps)
        else: M[m.group(2)] = (0, r'\mathop{%s}%s' % (corps, r'\limits' if m.group(1) else r'\nolimits'))
    M['gui'] = (1, r'«\,#1\,»')            # \guillemotleft inconnu de KaTeX
    return M

def developper(t, M):
    for _ in range(6):
        avant = t
        for nom, (n, corps) in M.items():
            motif = re.compile(r'(?<!\\)\\' + nom + r'(?![A-Za-z])')   # pas « \\F » (saut de ligne puis F)
            out, i = [], 0
            for m in list(motif.finditer(t)):
                if m.start() < i: continue
                out.append(t[i:m.start()]); j = m.end(); args = []
                ok = True
                for _k in range(n):
                    try: a, j = arg(t, j)
                    except Exception: ok = False; break
                    args.append(a)
                if not ok: out.append(m.group(0)); i = m.end(); continue
                r = corps
                for k, a in enumerate(args): r = r.replace('#%d' % (k + 1), a)
                if j < len(t) and t[j].isalpha() and (n == 0 or re.search(r'\\[A-Za-z]+$', r)): r = r + ' '   # \ent{x}T : « \rfloor T »
                if r[:1].isalpha() and re.search(r'\\[A-Za-z]+$', t[max(0, m.start() - 40):m.start()]): r = ' ' + r
                out.append(r); i = j
            out.append(t[i:]); t = ''.join(out)
        if t == avant: break
    return t

# Symboles en formule dans un code en ligne (pseudo-code) : le site ne rend pas de formule dans `…`.
CODE_SYMB = {'leftarrow': '←', 'gets': '←', 'rightarrow': '→', 'geqslant': '⩾', 'leqslant': '⩽', 'geq': '≥', 'leq': '≤', 'neq': '≠', 'times': '×'}
CODE_MATH = re.compile(r'\$\s*\\(' + '|'.join(CODE_SYMB) + r')\s*\$')

def couleurs(brut, t):
    """\\definecolor{crouge}{RGB}{198,30,45} : le nom, inconnu de KaTeX et du navigateur, devient #c61e2d."""
    C = {}
    for m in re.finditer(r'\\definecolor\{(\w+)\}\{(RGB|rgb|HTML)\}\{([^}]*)\}', brut):
        nom, mod, v = m.groups()
        if mod == 'HTML': C[nom] = '#' + v.strip().lower()
        else:
            x = [float(y) for y in v.split(',')]
            if mod == 'rgb': x = [round(255 * y) for y in x]
            C[nom] = '#%02x%02x%02x' % tuple(int(y) for y in x)
    if not C: return t
    sub = lambda x: re.sub(r'\\(textcolor|color|colorbox)\{(\w+)\}', lambda m: '\\%s{%s}' % (m.group(1), C.get(m.group(2), m.group(2))), x)
    # Les figures (compilées par LaTeX, qui connaît ces noms) sont laissées telles quelles.
    morceaux = re.split(r'(\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}|\\begin\{tikz\w*\}.*?\\end\{tikz\w*\})', t, flags=re.S)
    return ''.join(m if k % 2 else sub(m) for k, m in enumerate(morceaux))

# ------------------------------------------------------------------ étiquettes cerclées et cellules fusionnées
CERCLES = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
def cercle_texte(x):
    """\\textcircled{3} hors formule : ③ ; autre contenu : (x)."""
    x = x.strip()
    return CERCLES[int(x) - 1] if x.isdigit() and 1 <= int(x) <= 20 else f'({x})'

def zones_maths(t):
    """Intervalles [début, fin[ du texte en mode mathématique ($…$, $$…$$, \\[…\\], \\(…\\), environnements d'équations)."""
    zones, i, n = [], 0, len(t)
    envs = r'(align|equation|gather|eqnarray|multline)\*?'
    while i < n:
        if t[i] == '\\':
            m = re.match(r'\\begin\{(' + envs + r')\}', t[i:])
            if m:
                fin = t.find('\\end{%s}' % m.group(1), i)
                fin = n if fin < 0 else fin
                zones.append((i, fin)); i = fin + 1; continue
            if t.startswith('\\[', i) or t.startswith('\\(', i):
                ferme = '\\]' if t[i + 1] == '[' else '\\)'
                fin = t.find(ferme, i + 2); fin = n if fin < 0 else fin
                zones.append((i, fin)); i = fin + 2; continue
            i += 2; continue
        if t[i] == '$':
            double = t.startswith('$$', i)
            j = i + (2 if double else 1)
            while j < n:
                if t[j] == '\\': j += 2; continue
                if t[j] == '$': break
                j += 1
            zones.append((i, j)); i = j + (2 if double else 1); continue
        i += 1
    return zones

def cercles(t):
    """\\textcircledd{…} (macro TikZ des feuilles) et \\textcircled{…} : KaTeX connaît \\textcircled en mode
    mathématique ; hors formule, on l'enveloppe dans $…$."""
    motif = re.compile(r'\\textrm\{\s*\\textcircledd?\{\s*\$?([^${}]*(?:\{[^{}]*\}[^${}]*)*)\$?\s*\}\s*\}|\\textcircledd?\{\s*\$?([^${}]*(?:\{[^{}]*\}[^${}]*)*)\$?\s*\}')
    # 1) jetons sans « $ » (le contenu $e_1$ fausserait le repérage des formules), 2) mode de chaque jeton.
    vals = []
    def jeton(m):
        vals.append((m.group(1) if m.group(1) is not None else m.group(2)).strip())
        return '\x00%d\x00' % (len(vals) - 1)
    t = motif.sub(jeton, t)
    zones = zones_maths(t)
    def dans(p): return any(a <= p < b for a, b in zones)
    return re.sub('\x00(\\d+)\x00', lambda m: ('\\textcircled{%s}' if dans(m.start()) else '$\\textcircled{%s}$') % vals[int(m.group(1))], t)

def menage_tableau(corps):
    """Réglages de mise en page des cellules, sans équivalent sur le site : étais (\\rule), \\newline,
    \\diagbox{ligne}{colonne} (case oblique : « ligne / colonne »)."""
    corps = re.sub(r'\\rule(\[[^\]]*\])?\{[^{}]*\}\{[^{}]*\}', '', corps)
    corps = re.sub(r'\\newline\b', ' ', corps)
    corps = re.sub(r'\\diagbox\{([^{}]*)\}\{([^{}]*)\}', r'\1 / \2', corps)
    return corps

def multicolonnes(corps):
    """\\multicolumn{n}{spec}{contenu} → contenu suivi de n-1 cellules vides (inconnu de KaTeX)."""
    while True:
        m = re.search(r'\\multicolumn\{(\d+)\}\{[^}]*\}\{', corps)
        if not m: return corps
        f = accolade(corps, m.end() - 1)
        corps = corps[:m.start()] + corps[m.end():f - 1] + ' &' * (int(m.group(1)) - 1) + corps[f:]

# ------------------------------------------------------------------ figures TikZ
DOSSIER_FIG = 'documents/figures'
def compiler_figure(code, pre):
    h = hashlib.sha256((pre + code).encode()).hexdigest()[:16]
    cible = f'{DOSSIER_FIG}/{h}.svg'
    if os.path.exists(cible): return cible
    os.makedirs(DOSSIER_FIG, exist_ok=True)
    garde = [l for l in pre.split('\n') if not re.match(r'\s*\\(documentclass|usepackage(\[[^]]*\])?\{(geometry|fancyhdr|lmodern)\}|pagestyle|fancyhf|fancyfoot|fancyhead|geometry)', l)
             and 'headrulewidth' not in l and 'footrulewidth' not in l]
    doc = '\\documentclass[border=4pt]{standalone}\n' + '\n'.join(garde) + '\n\\begin{document}\n' + code + '\n\\end{document}\n'
    with tempfile.TemporaryDirectory() as d:
        open(f'{d}/f.tex', 'w').write(doc)
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', 'f.tex'], cwd=d, capture_output=True, text=True, errors='replace')
        if not os.path.exists(f'{d}/f.pdf'):
            sys.stderr.write('ÉCHEC figure :\n' + r.stdout[-1500:] + '\n'); return None
        if re.search(r'^! ', r.stdout, re.M):   # erreur LaTeX : la figure est produite mais peut être fausse (29 nov.)
            err = re.search(r'^! .*(?:\n.*){0,3}', r.stdout, re.M).group(0)
            sys.stderr.write(f'figure {h} : erreur LaTeX : {err}\n')
        subprocess.run(['pdftocairo', '-svg', 'f.pdf', os.path.abspath(cible)], cwd=d, check=True)
    return cible

# ------------------------------------------------------------------ images (\\includegraphics)
# Les images ne sont pas dans les sources : on les cherche dans les dossiers de la variable
# d'environnement TEX2EXOS_IMAGES (séparés par « : »), par exemple après extraction du PDF
# de la feuille avec « pdfimages -png ». Le PNG est enveloppé dans un SVG dont la taille en pt
# reproduit celle du PDF (PNG à 96 ppp, multiplié par l'option scale=…), pour que le site
# l'affiche comme une figure TikZ.
def image_svg(nom, opts):
    import base64, struct
    for d in [x for x in os.environ.get('TEX2EXOS_IMAGES', '').split(':') if x]:
        for cand in (nom, nom + '.png'):
            src = os.path.join(d, cand)
            if os.path.isfile(src): break
        else: continue
        data = open(src, 'rb').read()
        if data[:8] != b'\x89PNG\r\n\x1a\n': sys.stderr.write(f'image {nom} : PNG attendu\n'); return None
        w, h = struct.unpack('>II', data[16:24])
        ms = re.search(r'scale\s*=\s*([\d.]+)', opts); k = float(ms.group(1)) if ms else 1.0
        wpt, hpt = w * 0.75 * k, h * 0.75 * k
        hsh = hashlib.sha256(data + opts.encode()).hexdigest()[:16]
        cible = f'{DOSSIER_FIG}/{hsh}.svg'
        os.makedirs(DOSSIER_FIG, exist_ok=True)
        open(cible, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{wpt:.1f}pt" height="{hpt:.1f}pt" viewBox="0 0 {w} {h}">'
                               f'<image width="{w}" height="{h}" xlink:href="data:image/png;base64,{base64.b64encode(data).decode()}"/></svg>\n')
        return cible
    sys.stderr.write(f'image introuvable : {nom} (variable TEX2EXOS_IMAGES)\n'); return None

# ------------------------------------------------------------------ conversion d'un fragment
EVERYMATH = re.compile(r'^[^%\n]*\\everymath\s*\{\s*\\displaystyle\s*\}', re.M)
GROS_OP = re.compile(r'\\(sum|prod|coprod|int|iint|iiint|oint|frac|binom|lim|limsup|liminf|sup|inf|max|min|bigcup|bigcap|bigoplus|bigotimes|bigsqcup|underset|overset|limits)(?![A-Za-z])')

OP_AFF = re.compile(r'\\(sum|prod|coprod|int|iint|iiint|oint|lim|limsup|liminf|sup|inf|max|min|bigcup|bigcap|bigoplus|bigotimes|bigsqcup)(?![A-Za-z])')
SANS_MATHS = re.compile(r'\\(text\w*|mathrm|operatorname\*?|mbox|label|textcolor|color|hspace|mathbb|mathcal|mathfrak|mathscr)(?![A-Za-z])')

def _argument(v, i):
    """Fin de l'argument qui commence en v[i] (espaces sautés) : groupe {…}, commande ou caractère."""
    while i < len(v) and v[i] == ' ': i += 1
    if i >= len(v): return i
    if v[i] == '{': return accolade(v, i)
    if v[i] == '\\':
        m = re.match(r'\\([A-Za-z]+|.)', v[i:]); return i + m.end()
    return i + 1

def style_affiche(v):
    """Équivalent local de \\displaystyle, qui laisse la formule sécable en fin de ligne : \\frac et \\binom du niveau
    principal deviennent \\dfrac et \\dbinom, et les grands opérateurs, avec leurs bornes, \\mathop{\\displaystyle …}.
    Les exposants, indices, arguments de fractions et textes restent tels quels, comme sous \\displaystyle."""
    out = []; i = 0; n = len(v)
    while i < n:
        c = v[i]
        if c == '\\':
            m = re.match(r'\\([A-Za-z]+|.)', v[i:]); nom = m.group(0); j = i + m.end()
            # déjà traité (formule passée deux fois, audit du 21 déc. 2026) : recopié tel quel, sans redoubler le \mathop
            if nom == '\\mathop' and v.startswith('{\\displaystyle', j):
                k = _argument(v, j); out.append(v[i:k]); i = k; continue
            if nom in ('\\frac', '\\binom'):
                k = _argument(v, _argument(v, j))
                out.append('\\d' + nom[1:] + v[j:k]); i = k; continue
            if OP_AFF.fullmatch(nom):
                k = j
                while True:
                    mm = re.match(r'\s*(\\limits|\\nolimits)', v[k:])
                    if mm: k += mm.end(); continue
                    mm = re.match(r'\s*[_^]', v[k:])
                    if mm: k = _argument(v, k + mm.end()); continue
                    break
                out.append('\\mathop{\\displaystyle ' + v[i:k].strip() + '}'); i = k; continue
            if SANS_MATHS.fullmatch(nom):
                k = j
                while k < n and v[k] in ' [': 
                    if v[k] == '[': k = v.index(']', k) + 1
                    else: k += 1
                k = _argument(v, k) if k < n and v[k] == '{' else k
                out.append(v[i:k]); i = k; continue
            out.append(nom); i = j; continue
        if c in '^_':
            k = _argument(v, i + 1); out.append(v[i:k]); i = k; continue
        if c == '{':
            k = accolade(v, i); out.append('{' + style_affiche(v[i+1:k-1]) + '}'); i = k; continue
        out.append(c); i += 1
    return ''.join(out)

class Conv:
    def __init__(s, pre): s.pre = pre; s.ph = {}; s.n = 0
    def jeton(s, genre, val):
        # \everymath{\displaystyle} du préambule (feuilles de Licence, corrigés de MPSI et de MP) : KaTeX compose les
        # formules en ligne en style réduit ; style_affiche rend le style « affiché » là où il change le rendu (25 nov.).
        if genre == 'MI' and EVERYMATH.search(s.pre):
            val = style_affiche(val)
        # « [[X]] » (séries formelles) serait lu comme un renvoi au lexique par construire.py : « [{}[X]] », même rendu (7 déc.)
        if genre in ('MI', 'MD') and '[[' in val: val = val.replace('[[', '[{}[')  # crochets fermants non appariés possibles (9 déc.)
        s.n += 1; k = f'@@{genre}{s.n}@@'; s.ph[k] = (genre, val); return k

    def tableau(s, spec, corps):
        spec = re.sub(r'>\{[^}]*\}', '', spec); spec = re.sub(r'[pmb]\{[^}]*\}', 'l', spec)
        spec = spec.replace('Q', 'c').replace('@{}', '')
        # case colorée qui a un sens (ap-05-11 : inversibles en ocre, diviseurs de zéro en pétrole ; 29 nov.) : encadrée
        # dans la couleur de base ; les fonds d'en-tête (cfond) et les rangées colorées restent sans couleur
        corps = re.sub(r'\\cellcolor\{(?!cfond\b)(\w+)(?:![\d.]+)?\}', lambda m: '\\CASETEINTE{%s}' % m.group(1), corps)
        corps = re.sub(r'\\(rowcolor|cellcolor)(\[[^]]*\])?\{[^}]*\}', '', corps)
        corps = re.sub(r'\\(renewcommand|arraystretch)[^\n]*', '', corps)
        corps = re.sub(r'\\cline\{[^}]*\}', '', corps)        # filets partiels : inconnus de KaTeX
        corps = menage_tableau(multicolonnes(corps))
        lignes = s.couper_lignes(corps)
        out = []
        for li in lignes:
            hl = []
            li = li.strip()
            while li.startswith('\\hline'): hl.append('\\hline'); li = li[6:].strip()
            if not li: out.append(' '.join(hl)); continue
            cells = s.couper_cellules(li)
            out.append(' '.join(hl) + ' ' + ' & '.join(s.cellule(c) for c in cells))
        return '\\begin{array}{%s} %s \\end{array}' % (spec, ' \\\\ '.join(x for x in out if x is not None))

    def tableau_texte(s, spec, corps):
        """Tableau à rendre en HTML (le texte doit pouvoir passer à la ligne) : colonne p{…}
        ou cellule de texte longue. Les tableaux numériques restent des array KaTeX."""
        if re.search(r'[pmb]\{', spec): return True
        if '\\texttt{' in corps: return True          # code dans les cellules (feuilles Python) : tableau HTML
        # Depuis le design v5 des feuilles, les fonds d'en-tête s'appellent « cfond » au lieu de
        # « orange!50 », « corange!45 »… : on mesure les cellules avec l'ancien nom, pour que le choix
        # entre tableau HTML et array KaTeX ne dépende pas du renommage.
        corps = re.sub(r'\\(rowcolor|cellcolor)\{cfond\}', lambda m: '\\%s{orange!50}' % m.group(1), corps)
        for li in s.couper_lignes(corps):
            for c in s.couper_cellules(li):
                if len(re.sub(r'\$[^$]*\$', '', c).strip()) > 40: return True
        return False

    def tableau_html(s, corps):
        """Bloc ```tableau : une ligne par rangée, cellules séparées par « ¦ », texte et $formules$."""
        corps = menage_tableau(multicolonnes(corps))
        corps = re.sub(r'\\(rowcolor|cellcolor)(\[[^]]*\])?\{[^}]*\}', '', corps)
        corps = re.sub(r'\\(renewcommand|arraystretch)[^\n]*', '', corps)
        rangs = []
        for li in s.couper_lignes(corps):
            li = li.replace('\\hline', '').strip()
            if not li: continue
            cells = []
            for c in s.couper_cellules(li):
                c = re.sub(r'\\phantom\{(?:[^{}]|\{[^{}]*\})*\}', '', c).strip()
                c = re.sub(r'\\texttt\{((?:[^{}]|\\[{}])*)\}', lambda m: '`' + re.sub(r'\\([_%#&{}$])', r'\1', m.group(1)) + '`', c)
                # \textbf{… $x$ …} et \emph{…} : convertis avant le découpage aux $ (accolades appariées)
                for cmd, marque in (('textbf', '**'), ('emph', '*'), ('textit', '*')):
                    while True:
                        mm = re.search(r'\\' + cmd + r'\{', c)
                        if not mm: break
                        f = accolade(c, mm.end() - 1)
                        c = c[:mm.start()] + marque + c[mm.end():f - 1].strip() + marque + c[f:]
                parts = re.split(r'(\$[^$]*\$)', c); r = ''
                for q in parts:
                    if q.startswith('$'): r += '$' + s.tex_math(q[1:-1]) + '$'
                    else:
                        q = re.sub(r'\\textsc\{([^{}]*)\}', lambda m: m.group(1).upper(), q)
                        q = re.sub(r'\\(centering|arraybackslash|raggedright|raggedleft)\b\s*', '', q)
                        q = re.sub(r'\\textbf\{([^}]*)\}', r'**\1**', q); q = re.sub(r'\\emph\{([^}]*)\}', r'*\1*', q)
                        q = q.replace('\\og', '«').replace('\\fg{}', '»').replace('\\fg', '»').replace('~', ' ')
                        q = re.sub(r'\\(quad|qquad)\b|\\[,;:! ]', ' ', q)       # espacements entre formules
                        q = re.sub(r'\\oe\b\s?', 'œ', q); q = re.sub(r'\\textcircled\{([^{}]*)\}', lambda mm: cercle_texte(mm.group(1)), q)
                        r += q
                cells.append(re.sub(r'\s+', ' ', r).strip().replace('¦', '|'))
            rangs.append(' ¦ '.join(cells))
        return '\n'.join(rangs)

    def couper_lignes(s, corps):
        """Coupe aux \\\\ de niveau 0 (hors accolades et hors environnements imbriqués, ex. pmatrix)."""
        out, cur, d, env, i = [], '', 0, 0, 0
        while i < len(corps):
            if corps.startswith('\\begin{', i): env += 1
            elif corps.startswith('\\end{', i): env -= 1
            c = corps[i]
            if c == '{': d += 1
            elif c == '}': d -= 1
            if corps.startswith('\\\\', i) and d == 0 and env == 0:
                out.append(cur); cur = ''; i += 2
                m = re.match(r'\[[^]]*\]', corps[i:])
                if m: i += m.end()
                continue
            if c == '\\' and i + 1 < len(corps): cur += corps[i:i + 2]; i += 2; continue
            cur += c; i += 1
        out.append(cur); return out

    def couper_cellules(s, li):
        cells, d, cur, dollar = [], 0, '', False
        for i, c in enumerate(li):
            if c == '$' and (i == 0 or li[i-1] != '\\'): dollar = not dollar
            if c == '{': d += 1
            if c == '}': d -= 1
            if c == '&' and d == 0 and not dollar and (i == 0 or li[i-1] != '\\'): cells.append(cur); cur = ''
            else: cur += c
        cells.append(cur); return cells

    def cellule(s, c):
        c = c.strip().replace('\\hline', '')
        mt = re.match(r'\\CASETEINTE\{(\w+)\}\s*', c)
        if mt:
            r = s.cellule(c[mt.end():])
            C = {}
            for m in re.finditer(r'\\definecolor\{(\w+)\}\{(RGB|rgb|HTML)\}\{([^}]*)\}', s.pre):
                nom, mod, v = m.groups()
                if mod == 'HTML': C[nom] = '#' + v.strip().lower()
                else:
                    x = [float(y) for y in v.split(',')]
                    if mod == 'rgb': x = [round(255 * y) for y in x]
                    C[nom] = '#%02x%02x%02x' % tuple(int(y) for y in x)
            return '\\textcolor{%s}{\\boxed{%s}}' % (C.get(mt.group(1), mt.group(1)), r) if r else r
        # \textcolor{rouge}{$x$} : la couleur passe dans la formule (KaTeX connaît \textcolor en mode math)
        c = re.sub(r'\\textcolor\{(\w+)\}\{\s*\$([^$]*)\$\s*\}', r'$\\textcolor{\1}{\2}$', c)
        c = re.sub(r'\\textcolor\{\w+\}\{([^{}$]*)\}', r'\1', c)
        c = re.sub(r'\\phantom\{(?:[^{}]|\{[^{}]*\})*\}', '', c).strip()
        # \textbf{… $x$ …} : l'enveloppe est retirée avant le découpage aux $ (accolades appariées)
        while True:
            mm = re.search(r'\\(textbf|emph|textit)\{', c)
            if not mm: break
            f = accolade(c, mm.end() - 1); c = c[:mm.start()] + c[mm.end():f - 1] + c[f:]
        if not c: return ''
        parts = [p for p in re.split(r'(\$[^$]*\$)', c) if p]
        r = ''
        for k, p in enumerate(parts):
            if p.startswith('$'): r += p[1:-1]
            elif p.strip():
                q = s.texte_simple(p).replace('{', '').replace('}', '')
                if not q: continue
                if k > 0 and p[0].isspace(): q = ' ' + q
                if k < len(parts) - 1 and p[-1].isspace(): q = q + ' '
                r += '\\text{%s}' % q
        return r

    def texte_simple(s, p):
        p = re.sub(r'\\textbf\{([^}]*)\}', r'\1', p); p = re.sub(r'\\emph\{([^}]*)\}', r'\1', p)
        p = p.replace('\\og', '«').replace('\\fg{}', '»').replace('\\fg', '»').replace('~', ' ')
        p = re.sub(r'\\(phantom)\{[^}]*\}', '', p)
        return p.strip()

    def maths(s, t):
        """Extrait les formules et blocs spéciaux en jetons. Ordre : code, figures, tableaux, alignements, display, inline."""
        def rempl_env(t, nom, f):
            motif = re.compile(r'\\begin\{' + re.escape(nom) + r'\}')
            while True:
                # environnements imbriqués (tabular dans un tabular, f-p-05) : le plus intérieur d'abord
                ms = list(motif.finditer(t))
                if not ms: return t
                m = ms[-1]
                fin = t.index('\\end{%s}' % nom, m.end())
                t = t[:m.start()] + f(t[m.end():fin], t[m.start():fin + len('\\end{%s}' % nom)]) + t[fin + len('\\end{%s}' % nom):]
        t = rempl_env(t, 'lstlisting', lambda c, tout: s.jeton('SORT' if c.startswith('[sortie]') else 'CODE', re.sub(r'^\[[^]]*\]', '', c).strip('\n')))
        t = rempl_env(t, 'tikzpicture', lambda c, tout: s.jeton('FIG', tout))
        t = re.sub(r'\\includegraphics(\[[^\]]*\])?\{([^}]*)\}', lambda m: s.jeton('IMG', (m.group(2).strip(), m.group(1) or '')), t)
        def tab(c, tout):
            spec, j = arg(c, 0)
            # tableau de mise en page qui contient d'autres tableaux (titre « Loi 1 » au-dessus de chacun) : ses rangées
            # deviennent des paragraphes
            if re.search(r'@@TABH?\d+@@', c[j:]):
                return '\n\n' + '\n\n'.join(x.replace('\\hline', '').strip() for x in s.couper_lignes(c[j:]) if x.replace('\\hline', '').strip()) + '\n\n'
            if s.tableau_texte(spec, c[j:]): return s.jeton('TABH', s.tableau_html(c[j:]))
            return s.jeton('TAB', s.tableau(spec, c[j:]))
        t = rempl_env(t, 'tabular', tab)
        for env in ('align*', 'align', 'eqnarray*', 'equation*', 'equation', 'gather*'):
            cible = 'gathered' if env.startswith('gather') else 'aligned'
            if env.startswith('equation'):
                t = rempl_env(t, env, lambda c, tout: s.jeton('MD', c.strip()))
            else:
                t = rempl_env(t, env, lambda c, tout, cible=cible: s.jeton('MD', '\\begin{%s} %s \\end{%s}' % (cible, c.strip(), cible)))
        t = re.sub(r'(?<!\\)\\\[([\s\S]*?)\\\]', lambda m: s.jeton('MD', m.group(1).strip()), t)
        t = re.sub(r'\$\$([\s\S]*?)\$\$', lambda m: s.jeton('MD', m.group(1).strip()), t)
        t = re.sub(r'\\\(([\s\S]*?)\\\)', lambda m: s.jeton('MI', m.group(1)), t)
        # formules en ligne : un $ fermant n'est reconnu qu'au niveau 0 des accolades ($ imbriqués dans \text{…})
        out, i = [], 0
        while True:
            j = t.find('$', i)
            while j > 0 and t[j-1] == '\\': j = t.find('$', j + 1)
            if j < 0: out.append(t[i:]); break
            d, k = 0, j + 1
            while k < len(t):
                c = t[k]
                if c == '\\': k += 2; continue
                if c == '{': d += 1
                elif c == '}': d -= 1
                elif c == '$' and d == 0: break
                k += 1
            c = t[j+1:k]
            # formule en ligne réduite à un \boxed{\text{…}} long (feuilles de Structures algébriques) : la boîte ne se
            # coupe pas et déborderait sur téléphone ; formule centrée, avec la ponctuation qui suit
            bx = re.match(r'\s*\\boxed\s*\{', c)
            if bx and accolade(c, bx.end() - 1) == len(c.rstrip()) and len(re.sub(r'\\[A-Za-z]+|[{}\s]', '', c)) > 24:
                pm = re.match(r'\s*([.,;:])', t[k+1:])
                out.append(t[i:j]); out.append(s.jeton('MD', c.strip() + (pm.group(1) if pm else '')))
                i = k + 1 + (pm.end() if pm else 0); continue
            out.append(t[i:j]); out.append(s.jeton('MI', c)); i = k + 1
        # \boxed{…} écrit hors de toute formule (amsmath le compose alors comme une formule encadrée) : formule en ligne
        def encadres(x):
            while True:
                m = re.search(r'\\boxed\s*\{', x)
                if not m: return x
                f = accolade(x, m.end() - 1)
                # une formule encadrée en ligne ne se coupe pas : longue, elle passe en formule centrée (téléphone)
                if f - m.end() > 30:   # la ponctuation qui suit entre dans la formule centrée, comme pour \\[ … \\].
                    pm = re.match(r'\s*([.,;:])', x[f:]); g = f + pm.end() if pm else f
                    x = x[:m.start()] + s.jeton('MD', x[m.start():f] + (pm.group(1) if pm else '')) + x[g:]
                else: x = x[:m.start()] + s.jeton('MI', x[m.start():f]) + x[f:]
        return ''.join(x if re.fullmatch(r'@@MI\d+@@', x) else encadres(x) for x in out)

    def tex_math(s, m):
        m = re.sub(r'@@TAB\d+@@', lambda x: s.ph[x.group(0)][1], m)
        m = m.replace('\\textrm', '\\text')
        m = re.sub(r'\\textsuperscript\{([^{}]*)\}', r'$^{\\text{\1}}$', m)   # 1er dans \text{…} : sorti ci-dessous
        # \text{… $x$ …} : les $ imbriqués sont sortis du texte (le site découpe les formules sur $)
        def sortir(mm):
            debut = mm.start(); j = debut + len(mm.group(0)) - 1
            f = accolade(m2[0], j); contenu = m2[0][j+1:f-1]
            if '$' not in contenu: return None
            morceaux = contenu.split('$')
            r = ''.join(('\\text{%s}' % x if x else '') if k % 2 == 0 else '{' + x + '}' for k, x in enumerate(morceaux))
            m2[0] = m2[0][:debut] + r + m2[0][f:]; return True
        m2 = [m]
        while True:
            for mm in re.finditer(r'\\(text|mbox)\{', m2[0]):
                if sortir(mm): break
            else: break
        m = m2[0]
        m = re.sub(r'\\(medskip|smallskip|bigskip|noindent)\b', '', m)
        m = re.sub(r'\\renewcommand\s*\{?\\arraystretch\}?\s*\{[^}]*\}', '', m)   # interligne des tableaux : sans objet
        m = m.replace('\\og', '«').replace('\\fg{}', '»').replace('\\fg', '»')
        m = re.sub(r'\\(rowcolor|cellcolor)\{[^}]*\}', '', m)
        return re.sub(r'\s+', ' ', m).strip()

    def listes(s, t):
        def compteur(genre, n):
            if genre == 'arabic': return str(n)
            if genre in ('alph', 'Alph'): c = chr(96 + n); return c.upper() if genre == 'Alph' else c
            r, v = '', n
            for k, x in ((10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')):
                while v >= k: r += x; v -= k
            return r.upper() if genre == 'Roman' else r
        """Remplace enumerate/itemize par des paragraphes étiquetés."""
        jet = re.compile(r'\\begin\{(enumerate|itemize)\}(\[[^\]]*\])?|\\end\{(enumerate|itemize)\}|\\item(\[[^\]]*\])?')
        pile, out, i, dernier = [], [], 0, {}
        for m in jet.finditer(t):
            out.append(t[i:m.start()]); i = m.end()
            if m.group(1):
                opts = (m.group(2) or '')[1:-1]
                niveau = sum(1 for x in pile if x['type'] == 'enumerate') + (1 if m.group(1) == 'enumerate' else 0)
                style = 'puce'
                if m.group(1) == 'enumerate':
                    style = 'alpha)' if re.search(r'label\s*=\s*\\alph\*\)', opts) else ('(alpha)' if (niveau >= 2 or re.search(r'\(\\alph', opts)) else 'num')
                    # étiquette d'origine gardée (29 nov.) : label=(\Alph*), (\roman*), \arabic*), \textbf{\arabic*.}…
                    ml = re.search(r'label\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|[^,\]]*)', opts)
                    if ml:
                        modele = ml.group(1).strip()
                        if modele.startswith('{') and modele.endswith('}'): modele = modele[1:-1]
                        modele = re.sub(r'\\(textbf|textit|emph|textup|upshape|bfseries|itshape)\b\s*', '', modele).replace('{', '').replace('}', '').strip()
                        if re.fullmatch(r'[^\\]*\\(alph|Alph|roman|Roman|arabic)\*[^\\]*', modele): style = ('modele', modele)
                c = 0
                ms = re.search(r'start\s*=\s*(\d+)', opts)
                if ms: c = int(ms.group(1)) - 1
                # resume : reprend la dernière liste du même niveau et de même étiquette ; une liste intercalée d'un
                # autre modèle (les étapes (1)…(6) d'un algorithme, m1-acf-02-04) ne doit pas fausser le compteur
                if 'resume' in opts: c = dernier.get((niveau, str(style)), 0)
                pile.append({'type': m.group(1), 'style': style, 'c': c, 'niveau': niveau})
            elif m.group(3):
                if pile:
                    p = pile.pop(); dernier[(p['niveau'], str(p['style']))] = p['c']
                out.append('\n\n')
            else:
                if not pile: continue
                p = pile[-1]; p['c'] += 1
                if m.group(4):
                    lab = m.group(4)[1:-1].strip()
                    if 'bullet' in lab: lab = '•'
                    else:
                        for _ in range(3): lab = re.sub(r'\\textbf\{([^{}]*)\}', r'\1', lab)
                    out.append('\n\n' + (lab + ' ' if lab == '•' else f'**{lab}** '))
                elif p['type'] == 'itemize': out.append('\n\n• ')
                elif isinstance(p['style'], tuple):
                    out.append('\n\n**' + re.sub(r'\\(alph|Alph|roman|Roman|arabic)\*', lambda mm: compteur(mm.group(1), p['c']), p['style'][1]) + '** ')
                elif p['style'] == 'num': out.append(f'\n\n**{p["c"]}.** ')
                elif p['style'] == 'alpha)': out.append(f'\n\n**{chr(96 + p["c"])})** ')
                else: out.append(f'\n\n**({chr(96 + p["c"])})** ')
        out.append(t[i:])
        r = ''.join(out)
        # « **1.** » suivi directement d'une sous-question : fusion sur un même paragraphe
        r = re.sub(r'(\*\*[^*\n]{1,6}\*\* )\s*\n\n(\*\*\(?[a-z]\)\*\* )', r'\1\2', r)
        return r

    def texte(s, t):
        # \fbox{…} (cartes de ma-01-02) : boîte KaTeX ; les étais \rule et les espaces de réglage sont retirés
        while True:
            mm = re.search(r'\\fbox\s*\{', t)
            if not mm: break
            f = accolade(t, mm.end() - 1)
            c = re.sub(r'\\rule(\[[^\]]*\])?\{[^{}]*\}\{[^{}]*\}', '', t[mm.end():f - 1])
            c = re.sub(r'\\text(sf|rm|bf|tt)\{([^{}]*)\}', r'\2', c)
            c = re.sub(r'\\[ ,;]|~', ' ', c).strip()
            if re.search(r'\\begin\{|\\item\b|\n\s*\n', c):   # boîte autour d'un bloc (liste, minipage) : le bloc seul
                t = t[:mm.start()] + t[mm.end():f - 1] + t[f:]
            elif '@@' in c:   # boîte qui contient une formule : \boxed (formule et texte), comme le PDF l'encadre
                parts = re.split(r'(@@MI\d+@@)', c)
                if all(re.fullmatch(r'@@MI\d+@@', x) or '@@' not in x for x in parts):
                    m_ = ''.join(s.ph[x][1] if re.fullmatch(r'@@MI\d+@@', x) else ('\\text{%s}' % x if x.strip() else x) for x in parts)
                    # longue, la boîte ne se coupe pas : formule centrée, ponctuation finale comprise (règle des \boxed)
                    longue = len(re.sub(r'\\[A-Za-z]+|[{}\s]', '', m_)) > 24
                    t = t[:mm.start()] + s.jeton('MD' if longue else 'MI', '\\boxed{%s}' % m_.strip()) + t[f:]
                else: t = t[:mm.start()] + c + t[f:]
            else: t = t[:mm.start()] + s.jeton('MI', '\\fbox{%s}' % c) + t[f:]
        # Raisonnement d'élève à analyser (environnement redaction des feuilles MPSI) : paragraphe cité « > … »
        t = re.sub(r'\\begin\{redaction\}(.*?)\\end\{redaction\}', lambda m: '\n\n> ' + re.sub(r'\s*\n\s*', ' ', m.group(1)).strip() + '\n\n', t, flags=re.S)
        t = s.listes(t)
        t = re.sub(r'\\textsc\{([^{}]*)\}', lambda m: m.group(1).upper(), t)  # siècles en petites capitales
        t = re.sub(r'\\textcircled\{([^{}]*)\}', lambda m: cercle_texte(m.group(1)), t)
        t = re.sub(r'\\texttt\{((?:[^{}]|\\[{}])*)\}', lambda m: '`' + re.sub(r'\\([_%#&{}$])', r'\1', CODE_MATH.sub(lambda x: CODE_SYMB[x.group(1)], m.group(1))) + '`', t)  # code en ligne
        rep = [(r'\\textbf\{\\itshape\s*([^}]*)\}', r'**\1**'), (r'\{\\itshape\s*([^}]*)\}', r'*\1*'),
               (r'\\textsuperscript\{(e|ème|eme)\}', 'ᵉ'), (r'\\textsuperscript\{(ère|re)\}', 'ʳᵉ'),
               (r'\\textsuperscript\{([^}]*)\}', r'\1'), (r'\\underline\{([^{}]*)\}', r'\1'),
               (r'\\textcolor\{[^}]*\}\{([^{}]*)\}', r'\1'), (r'\\texttt\{([^{}]*)\}', r'`\1`'),
               (r'\\textbf\{([^{}]*)\}', lambda m: '**' + re.sub(r'\*\*([^*]*)\*\*', r'\1', m.group(1)) + '**'), (r'\\(emph|textit)\{([^{}]*)\}', r'*\2*'),
               (r'\\(phantom|hspace|vspace|needspace|Needspace)\*?\{[^{}]*\}', ''), (r'\\[A-Za-z]+\s*=\s*-?[\d.]+\s*(em|pt|ex|cm|mm|in|bp)?', ''), (r'\\(setlength|addtolength)\s*\{?\\[A-Za-z]+\}?\s*\{[^{}]*\}', ''), (r'\\renewcommand\{\\arraystretch\}\{[^}]*\}', ''),
               (r'\\(medskip|smallskip|bigskip|medbreak|noindent|newpage|centering|hfill|par|raggedright|Large|large|small)\b', ' '),
               (r'\\begin\{minipage\}(\[[^\]]*\])?\{[^{}]*\}', '\n\n'), (r'\\end\{minipage\}', '\n\n'),
               (r'\\begin\{(center|quote|multicols|flushleft|flushright|tcolorbox)\}(\{\d+\})?(\[[^\]]*\])?', '\n\n'), (r'\\end\{(center|quote|multicols|flushleft|flushright|tcolorbox)\}', '\n\n'),
               (r'\\og\s*', '« '), (r'\s*\\fg\{\}', ' »'), (r'\s*\\fg\b', ' »'), (r'\\oe\b\s?', 'œ'), (r'\\textbackslash', '\\\\'),
               (r'\\checkmark', '✓'), (r'\\quad|\\qquad', ' '), (r'\\[,;:]', ' '), (r'\\ ', ' '), (r'~', ' '), (r'\\\\(\[[^\]]*\])?', '\n\n'),
               (r'\\dots|\\ldots', '…'), (r'\\%', '%'), (r'\\&', '&'), (r"\\'", "'")]
        for a, b in rep:
            for _ in range(3): t = re.sub(a, b, t)
        # \textbf / \emph à accolades imbriquées (\eunc{} dans \emph{…}) : appariement explicite
        while True:
            mm = re.search(r'\\(textbf|emph|textit)\{', t)
            if not mm: break
            try: f = accolade(t, mm.end() - 1)
            except ValueError: t = t[:mm.start()] + t[mm.end():]; continue
            marque = '**' if mm.group(1) == 'textbf' else '*'
            dedans = t[mm.end():f - 1].strip()
            if marque == '**': dedans = re.sub(r'\*\*([^*]*)\*\*', r'\1', dedans)   # gras déjà converti à l'intérieur
            t = t[:mm.start()] + marque + dedans + marque + t[f:]
        t = re.sub(r'\\[A-Za-z]+(?=\{)', '', t)          # commande inconnue suivie d'un groupe : on garde le contenu
        t = re.sub(r'(?<!\\)[{}]', '', t)
        t = re.sub(r'\\[A-Za-z]+\*?', '', t)               # commandes résiduelles (mise en page)
        paras = [re.sub(r'[ \t]*\n[ \t]*', ' ', p).strip() for p in re.split(r'\n\s*\n', t)]
        paras = [re.sub(r' {2,}', ' ', p) for p in paras if p.strip()]
        return paras

    def restaurer(s, paras):
        out = []
        for p in paras:
            p = re.sub(r'@@MI\d+@@', lambda x: '$' + s.tex_math(s.ph[x.group(0)][1]) + '$', p)
            p = re.sub(r'@@MD\d+@@', lambda x: '\n$$' + s.tex_math(s.ph[x.group(0)][1]) + '$$\n', p)
            p = re.sub(r'@@TAB\d+@@', lambda x: '\n$$' + s.ph[x.group(0)][1] + '$$\n', p)
            p = re.sub(r'@@TABH\d+@@', lambda x: '\n\n```tableau\n' + s.ph[x.group(0)][1] + '\n```\n\n', p)
            def code(x): return '\n\n```python\n' + s.ph[x.group(0)][1] + '\n```\n\n'
            p = re.sub(r'@@CODE\d+@@', code, p)
            p = re.sub(r'@@SORT\d+@@', lambda x: '\n\n```sortie\n' + s.ph[x.group(0)][1] + '\n```\n\n', p)
            def fig(x):
                f = compiler_figure(s.ph[x.group(0)][1], s.pre)
                return f'\n\n![Figure]({f})\n\n' if f else '\n\n*La figure est dans le PDF de la feuille.*\n\n'
            p = re.sub(r'@@FIG\d+@@', fig, p)
            def img(x):
                f = image_svg(*s.ph[x.group(0)][1])
                return f'\n\n![Figure]({f})\n\n' if f else '\n\n*La figure est dans le PDF de la feuille.*\n\n'
            p = re.sub(r'@@IMG\d+@@', img, p)
            p = re.sub(r'\n{3,}', '\n\n', p).strip()
            p = re.sub(r'^\s*\n', '', p)
            # formule centrée suivie d'un numéro de question : la question ouvre un paragraphe (29 nov.)
            p = re.sub(r'\$\$\n[ \t]*(?=\*\*\(?[0-9A-Za-z]{1,4}[.)]\)?\*\*)', '$$\n\n', p)
            out.append(p)
        return '\n\n'.join(x for x in out if x.strip())

    def convertir(s, t):
        t = s.maths(t)
        return typographie(sans_arobase(s.restaurer(s.texte(t))))

# Typographie française : espace insécable (U+00A0) avant « : », espace fine insécable (U+202F) avant « ; »,
# « ? », « ! » et à l'intérieur des guillemets, pour que le navigateur ne rejette jamais le signe seul en début
# de ligne (demande du 4 novembre 2026, visible au vidéoprojecteur). Les formules ($…$, $$…$$), le code en ligne
# et les blocs de code (sauf les tableaux, qui sont du texte) ne sont pas touchés.
PROTEGE = re.compile(r'```(?!tableau)[\s\S]*?```|`[^`\n]*`|\$\$[\s\S]+?\$\$|\$[^$]+?\$')
def typographie(t):
    def texte(x):
        # (?<=\S) : jamais l'indentation d'une ligne, seulement l'espace qui suit un mot ou une formule
        x = re.sub(r'(?<=\S)[ \t\u202f\u00a0]+:', '\u00a0:', x)
        x = re.sub(r'(?<=\S)[ \t\u00a0\u202f]+([;?!])', '\u202f\\1', x)
        x = re.sub(r'«[ \t\u00a0]+(?=\S)', '«\u202f', x)
        x = re.sub(r'(?<=\S)[ \t\u00a0]+»', '\u202f»', x)
        # tirets de LaTeX hors formules et hors code (29 nov.) : « --- » cadratin, « -- » demi-cadratin
        x = re.sub(r'(?<![-!<])---(?![->])', '—', x)
        x = re.sub(r'(?<![-!<])--(?![->])', '–', x)
        return x
    # les parties protégées sont remplacées par un jeton (sans espace) le temps de la retouche : une formule
    # suivie de « : » compte comme un mot, et les jetons gardent les sauts de ligne de ce qu'ils cachent
    gardes = []
    def jeton(m): gardes.append(m.group(0)); return '\ue000%d' % (len(gardes) - 1) + '\n' * m.group(0).count('\n') + '\ue001'
    # Les clôtures d'un bloc ```tableau (dont le contenu est retouché) sont d'abord remplacées par des
    # marques : sinon la clôture serait prise pour du code en ligne et décalerait la protection des blocs suivants.
    t = re.sub(r'```tableau\n([\s\S]*?)\n```', lambda m: '\ue002' + m.group(1) + '\ue003', t)
    x = texte(PROTEGE.sub(jeton, t))
    x = re.sub(r'\ue000(\d+)\n*\ue001', lambda m: gardes[int(m.group(1))], x)
    return x.replace('\ue002', '```tableau\n').replace('\ue003', '\n```')

def sans_arobase(t):
    """KaTeX refuse les séparateurs @{…} d'un préambule d'array : on les ôte (« l@{\\qquad}l » devient
    « ll »), l'espacement entre colonnes revenant à celui de KaTeX."""
    out, k = [], 0
    for m in re.finditer(r'\\begin\{array\}\{', t):
        if m.start() < k: continue
        i = m.end() - 1; f = accolade(t, i)
        out.append(t[k:i]); out.append(re.sub(r'@\{(?:[^{}]|\{[^{}]*\})*\}', '', t[i:f])); k = f
    out.append(t[k:])
    return ''.join(out)

# ------------------------------------------------------------------ découpage en exercices
# Deux formes d'en-tête : \exo{N : titre}{\etoiles} (macro des feuilles), ou
# \noindent\textbf{\underline{Exercice N : titre}} suivi des étoiles ($\star\star$ ou \etoilesv).
# Les titres peuvent contenir des formules à accolades : lecture par accolades appariées.
TETE = re.compile(r'\\exo\{|\\noindent\s*\\textbf\{\s*\\underline\{\s*Exercice\s')
PARTIE = re.compile(r'\\partie\{|\\subsection\*\{\\textcolor\{blue\}\{')

def parties(t):
    """Titres de partie, lus par accolades appariées (ils peuvent contenir $\\mathbb{Z}$) : [(début, titre)]."""
    r = []
    for m in PARTIE.finditer(t):
        f = accolade(t, m.end() - 1)
        ti = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'\1', t[m.end():f - 1])   # titre pour le PDF ignoré
        r.append((m.start(), re.sub(r'\s+', ' ', ti).strip()))
    return r
ETOILES = {'etoile': 1, 'etoiles': 2, 'etoilesss': 3, 'etoilesv': 4}

def entetes(t):
    """Liste de (début, fin, texte de l'en-tête, nombre d'étoiles ; 0 si non indiqué)."""
    r = []
    for m in TETE.finditer(t):
        if m.group(0).startswith('\\exo'):
            j = accolade(t, m.end() - 1); tete = t[m.end():j - 1]
            et = 0
            k = j
            while k < len(t) and t[k] in ' \t\n': k += 1
            if k < len(t) and t[k] == '{':
                f = accolade(t, k); me = re.search(r'\\(etoilesv|etoilesss|etoiles|etoile)\b', t[k:f])
                if me: et = ETOILES[me.group(1)]
                elif '\\star' in t[k:f]: et = t[k:f].count('\\star')
                j = f
        else:
            debut_tb = t.index('{', m.start() + len('\\noindent'))
            j = accolade(t, debut_tb)
            interieur = t[debut_tb + 1:j - 1]
            iu = interieur.index('{'); fu = accolade(interieur, iu)
            tete = re.sub(r'^\s*Exercice\s+', '', interieur[iu + 1:fu - 1])
            et = 0
            ms = re.match(r'\s*(\$[^$]*\$|\\(etoilesv|etoilesss|etoiles|etoile)\b)', t[j:])
            if ms:
                et = ETOILES[ms.group(2)] if ms.group(2) else ms.group(1).count('\\star')
                j += ms.end()
        r.append((m.start(), j, tete.strip(), et))
    return r

def decouper(t):
    evts = sorted([(d, 'P', ti) for d, ti in parties(t)] + [(e[0], 'E', e) for e in entetes(t)], key=lambda x: x[0])
    exos, partie = [], None
    for k, (pos, genre, m) in enumerate(evts):
        if genre == 'P': partie = m; continue
        fin = evts[k + 1][0] if k + 1 < len(evts) else t.index('\\end{document}')
        _, fin_tete, tete, et = m
        mn = re.match(r'(\d+)\s*(?:[-:–]\s*(.*))?$', tete, re.S)
        num, titre = int(mn.group(1)), re.sub(r'\s+', ' ', (mn.group(2) or '')).strip()
        corps = t[fin_tete:fin]
        exos.append({'numero': num, 'titre': titre[:1].upper() + titre[1:] if titre else '', 'partie': partie, 'etoiles': et, 'corps': corps, 'pos': pos})
    return exos

def sources(t_brut):
    """Sources indiquées en commentaire juste avant un exercice : « % Source : … » → {numéro: texte} ;
    « % Inspiré de : … » donne « inspiré de … »."""
    r = {}
    # « TD02_2020.pdf (Lyon 1) » : l'attribution donnée une fois vaut pour les autres mentions du même fichier
    attrib = {}
    for m in re.finditer(r'([\w.-]+)\.pdf\s*\(([^()]*)\)', '\n'.join(re.findall(r'%\s*(?:Sources?|Inspiré de)\s*:(.*)', t_brut))):
        attrib.setdefault(m.group(1), m.group(2).strip())
    # « liste 1 (Bordeaux 2016), exercice 1 » (feuilles de Géométrie différentielle, 26 nov.) : l'attribution vaut
    # pour les autres listes de la feuille
    m = re.search(r'%\s*(?:Sources?|Inspiré de)\s*:.*?\b(?:liste|feuille) \d+ \(([^()]*\d{4})\)', t_brut)
    if m: attrib['__liste__'] = m.group(1).strip()
    tete = r'(?:(?:\\par\s*)?\\[Nn]eedspace\*?\{[^}]*\}\s*)?(?:\\exo(?:orig)?\{|\\noindent\s*\\textbf\{\s*\\underline\{\s*Exercice\s+)(\d+)'
    for m in re.finditer(r'%\s*(Sources?|Inspiré de)\s*:\s*(.*)\n(?:%[^\n]*\n|\s*\n|\\newpage\s*\n)*' + tete, t_brut):
        texte = m.group(2).strip()
        # Source écrite sur plusieurs lignes de commentaire (feuilles de Structures algébriques, nov. 2026) : une ligne
        # suivante la continue si une parenthèse est restée ouverte, si la ligne précédente finit par « , ; ( » ou si
        # elle commence par une minuscule ou un chiffre ; sinon c'est une note de travail, qui n'est pas reprise.
        for l in t_brut[m.end(2):m.start(3)].split('\n')[1:]:
            l = l.strip()
            if not l.startswith('%') or re.match(r'%\s*[-=]{4,}', l): break
            l = l.lstrip('%').strip()
            if not l: break
            ouvert = texte.count('(') > texte.count(')')
            note = re.match(r"[A-ZÀ-Ÿ][\w’' -]*?\s*:", l)
            if ouvert or re.search(r'[,;(]$', texte) or re.match(r'[a-zà-ÿ0-9(]', l) or (not note and not texte.rstrip().endswith('.')): texte += ' ' + l
            else: break
        texte = texte.replace('~', ' ')
        # Les commentaires LaTeX sont souvent écrits sans accents : titre du polycopié rétabli.
        texte = texte.replace('Mathematiques : du lycee aux CPGE', 'Mathématiques : du lycée aux CPGE')
        if source_interne(texte): continue   # exercice composé pour la feuille : rien n'est affiché
        texte = source_lisible(texte, attrib)
        if not texte: continue
        r[int(m.group(3))] = texte if m.group(1).startswith('Source') else 'inspiré de ' + texte   # affiché « Source : inspiré de … »
    return r

def _parties(texte, sep=';'):
    """Découpe au séparateur hors parenthèses."""
    parts, prof, cour = [], 0, ''
    for ch in texte:
        prof += (ch == '(') - (ch == ')')
        if ch == sep and prof == 0: parts.append(cour); cour = ''
        else: cour += ch
    return parts + [cour]

def source_lisible(texte, attrib):
    """Source telle qu'un lecteur peut s'en servir (feuilles de Licence, nov. 2026) : seule la première phrase, la liste
    des références, est gardée (les remarques qui suivent, « Correction : … », « La question 3 est ajoutée. », sont des
    notes de travail) ; les parties qui ne renvoient à rien de consultable (document photographié, exercice composé
    pour la feuille, « les questions … sont reportées … ») et les parenthèses qui parlent des feuilles sont retirées ;
    un nom de fichier devient « attribution (nom) » : « TD02_2020.pdf (Lyon 1) » → « Lyon 1 (TD02 2020) »."""
    prof, fin = 0, len(texte)
    for i, ch in enumerate(texte):
        prof += (ch == '(') - (ch == ')')
        if ch == '.' and prof == 0 and re.match(r'\.\s+[A-ZÉÈÀ«]', texte[i:]) and not re.search(r'(^|[\s(])[A-Z]$', texte[:i]) \
                and not re.search(r'\b(chap|ch|ex|vol|éd|cf|p|pp|t)$', texte[:i]):  # « polycopié, chap. II » (9 déc.)
            fin = i; break
    garde = []
    for x in _parties(texte[:fin]):
        x = x.strip().rstrip('.')
        if not x or re.match(r'(exercice composé pour|promesse de|(les? )?questions?\b|la question\b)', x, re.I) or re.search(r'photographi', x, re.I):
            continue
        # notes de travail des feuilles de Probabilités (24 nov.) : renvois internes, devoirs de l'auteur
        if re.match(r"(V\d+ et V\d+ |l'application finale est|devoir en temps libre|conservée? au ch)", x, re.I):
            continue
        # Géométrie différentielle (26 nov.) : « manuel (photos) » est un manuel photographié, sans titre ; les
        # « créations » sont des exercices composés pour la feuille
        if re.match(r'(manuel\b|créations?\b|on\s)', x, re.I):
            continue
        if attrib.get('__liste__'):
            x = re.sub(r'^(?:liste|feuille) (\d+)(?: \([^()]*\d{4}\))?', lambda m: f"{attrib['__liste__']}, feuille {m.group(1)}", x)
        x = re.sub(r',\s*même modèle$', '', x)
        x = re.sub(r'\s*[:;]\s*la simulation[^()]*', '', x)
        x = re.sub(r'\bTD vecteurs discrets\b', 'Annales ESCP-HEC (TD « Vecteurs aléatoires discrets »)', x)
        x = re.sub(r'\bBordeaux TD\s*(\d+) ex\. (\d+)', r'Bordeaux, TD \1, exercice \2', x)
        # parenthèses (même imbriquées) qui parlent des feuilles : notes internes ; les parenthèses citées entre
        # guillemets (« d) ») ne comptent pas
        x = re.sub(r'\s*\(«[^»]*»\)', '', x)   # citation de l'énoncé d'origine entre parenthèses : note
        x = re.sub(r',\s*démontrés? ici\b.*$', '', x)   # « …, démontrés ici car utilisés … » : note
        x = re.sub(r'«[^»]*»', lambda m: m.group(0).replace('(', '\x01').replace(')', '\x02'), x)
        while True:
            prof, deb, sup = 0, None, None
            for i, ch in enumerate(x):
                if ch == '(':
                    if prof == 0: deb = i
                    prof += 1
                elif ch == ')':
                    prof -= 1
                    if prof == 0 and deb is not None and re.search(r'feuille|report|corrig|coquille|ajout|fusionn|inventaire|intégr|gardés?\b|déplac|décision|renvoi|statistique, L3|\bcours\b|doublons?\b|photo|bonus|supposé|n.est pas repris|indication|rappelée? dans|(?:proposition|théorème) \d|chapitre \d', x[deb:i]): sup = (deb, i + 1); break
            if not sup: break
            x = (x[:sup[0]].rstrip() + x[sup[1]:]).strip()
        x = x.replace('\x01', '(').replace('\x02', ')')
        joli = lambda n: n.replace('_', ' ')
        x = re.sub(r'([\w.-]+)\.pdf\s*\(([^()]*)\)', lambda m: f'{m.group(2).strip()} ({joli(m.group(1))})', x)
        nu = re.match(r'([\w.-]+)\.pdf\b', x)
        if nu and nu.group(1) not in attrib and re.fullmatch(r'(fic|f)\d+', nu.group(1)): continue   # numéro de fichier seul
        x = re.sub(r'([\w.-]+)\.pdf\b', lambda m: f'{attrib[m.group(1)]} ({joli(m.group(1))})' if m.group(1) in attrib else joli(m.group(1)), x)
        garde.append(x)
    return ' ; '.join(garde)

def source_interne(texte):
    """Vrai si la source ne renvoie à aucun document extérieur : chaque partie (séparée par « ; » hors
    parenthèses) est « exercice composé pour la feuille… » ou « promesse de la feuille… »."""
    parts, prof, cour = [], 0, ''
    for ch in texte:
        prof += (ch == '(') - (ch == ')')
        if ch == ';' and prof == 0: parts.append(cour); cour = ''
        else: cour += ch
    parts.append(cour)
    # Un document photographié ne renvoie le lecteur à rien qu'il puisse consulter ; les noms de fichiers sont
    # traités par source_lisible (attribution, ou retrait des numéros de fichier sans attribution).
    return all(re.match(r'\s*(exercice composé pour (la|cette) feuille|promesse de (la|cette) feuille'
                        r'|feuille [^,;]*photographiée)', x, re.I) for x in parts)

def pages(pdf):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True, errors='replace').stdout).group(1))
    r = {}
    for p in range(1, n + 1):
        txt = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True, errors='replace').stdout
        for m in re.finditer(r'^(?:Exercice|EXERCICE) (\d+)\b', txt, re.M): r.setdefault(int(m.group(1)), p)
    return r

def feuille(tex):
    brut = lire(tex)
    # Le vrai \begin{document}, en début de ligne : le préambule v5 le cite dans un commentaire.
    m = re.search(r'(?m)^[ \t]*\\begin\{document\}', brut)
    pre, corps = brut[:m.start()], brut[m.end():]
    # Blocs de code (lstlisting, et les environnements python et sortie des feuilles Python) : mis à l'abri
    # avant le retrait des commentaires (« % » est l'opérateur modulo) et le développement des macros.
    blocs = []
    def abri(m):
        blocs.append((m.group(1), m.group(2))); return '@@BLOCCODE%d@@' % (len(blocs) - 1)
    corps = re.sub(r'\\begin\{(lstlisting|python|sortie)\}(.*?)\\end\{\1\}', abri, corps, flags=re.S)
    corps_sc = sans_commentaires(corps)
    # Macros définies après \begin{document} (ex. \graduations) : déplacées dans le préambule,
    # pour être développées dans le texte et connues à la compilation des figures.
    defs = []
    # \renewcommand compris : une commande déjà définie par le préambule commun (\cl, \Q…) et redéfinie
    # par la feuille garde la définition de la feuille, placée après celle du préambule.
    for m in list(re.finditer(r'\\(?:re)?newcommand\*?\s*\{?\\(?!arraystretch)[A-Za-z]+\}?\s*(?:\[\d\])?\s*\{', corps_sc))[::-1]:
        f = accolade(corps_sc, m.end() - 1)
        defs.insert(0, corps_sc[m.start():f]); corps_sc = corps_sc[:m.start()] + corps_sc[f:]
    # \tikzset{…}, \tikzstyle et \colorlet placés après \begin{document} (styles des graphes de f-me-09, 29 nov.) :
    # sans eux, les figures compilées à part perdaient leurs flèches et leurs styles de nœuds
    for m in list(re.finditer(r'\\tikzset\s*\{|\\colorlet\s*\{[^{}]*\}\s*\{', corps_sc))[::-1]:
        f = accolade(corps_sc, m.end() - 1)
        defs.insert(0, corps_sc[m.start():f]); corps_sc = corps_sc[:m.start()] + corps_sc[f:]
    for m in list(re.finditer(r'\\tikzstyle\s*\{[^{}]*\}\s*=\s*\[', corps_sc))[::-1]:
        f = corps_sc.index(']', m.end()) + 1
        defs.insert(0, corps_sc[m.start():f]); corps_sc = corps_sc[:m.start()] + corps_sc[f:]
    if defs: pre = pre + '\n' + '\n'.join(defs) + '\n'
    M = lire_macros(sans_commentaires(pre))
    corps_sc = re.sub(r'\\(?:euro|texteuro)(?:\{\})?', '€', corps_sc)
    M.pop('textcircledd', None)                    # dessin TikZ d'un cercle : traité par cercles()
    if 'code' in M: M['code'] = (1, r'\texttt{#1}')   # code en ligne des feuilles Python (sans couleur)
    corps = developper(corps_sc, M)
    # Étiquette cerclée dessinée en ligne : \tikz[baseline=(n.base)]{\node[circle,…] (n) {$e_{1}$};}
    corps = re.sub(r'\\tikz\s*\[baseline=\(\w+\.base\)\]\s*\{%?\s*\\node\[circle[^\]]*\]\s*\(\w+\)\s*\{\s*\$?((?:[^{}$]|\{[^{}]*\})*)\$?\s*\}\s*;?\s*\}',
                   lambda m: '\\textcircledd{%s}' % m.group(1).strip(), corps)
    corps = cercles(corps)
    corps = couleurs(brut, corps)
    # Chiffre coloré dans une cellule ou dans le texte : \textcolor{#…}{$2$} devient $\textcolor{#…}{2}$.
    corps = re.sub(r'\\textcolor\{(#[0-9a-fA-F]{6})\}\{\$([^$]*)\$\}', r'$\\textcolor{\1}{\2}$', corps)
    corps = re.sub(r'\\texttt\{((?:[^{}]|\\[{}])*)\}', lambda m: '\\texttt{%s}' % CODE_MATH.sub(lambda x: CODE_SYMB[x.group(1)], m.group(1)), corps)
    def remettre(m):
        env, c = blocs[int(m.group(1))]
        opt = '[sortie]' if env == 'sortie' else ''
        if env == 'lstlisting': c = re.sub(r'^\[[^]]*\]', '', c)
        elif c.startswith('['): c = re.sub(r'^\[[^]]*\]', '', c)
        return '\\begin{lstlisting}' + opt + c + '\\end{lstlisting}'
    corps = re.sub(r'@@BLOCCODE(\d+)@@', remettre, corps)
    return pre, corps, sources(brut)

# Exercices sans étoile dans les .tex (Vrai ou faux et QCM de fin de feuille) : difficulté donnée sur le site
# (décision de l'auteur, 29 nov. 2026) : 1 pour une application directe du cours, 2 pour un Vrai ou faux de synthèse
# qui demande des contre-exemples (comme ma-01-42). Ne vaut que si le .tex ne porte pas d'étoiles.
ETOILES_SITE = {**{f'ap-0{k}-{n}': 2 for k, n in ((1, 29), (2, 23), (3, 20), (4, 18), (5, 20), (6, 19), (7, 20), (8, 19), (9, 23))},
                'p-01-26': 1, 'p-01-27': 1, 's-11-31': 1, 's-11-32': 1, 't-10-31': 1, 't-10-32': 1}

# Phrase de tête de feuille reprise sur le site (les paragraphes de notations ne le sont pas, décision de l'auteur du
# 28 nov.) : placée en tête du premier exercice, faute de champ de description pour les feuilles.
TETE_FEUILLE = {'f-l3-in-06': '*Les exercices de cette feuille utilisent librement le théorème de Fubini-Tonelli (chapitre 7, théorèmes 2 et 3).*'}

def main():
    en_tex, co_tex, en_pdf, co_pdf, fid, pref = sys.argv[1:7]
    # Feuille sans corrigé : « - » à la place du .tex et du PDF du corrigé.
    sans_corrige = co_tex == '-'
    pre_e, t_e, src = feuille(en_tex)
    pre_c, t_c, _ = (pre_e, '\\end{document}', {}) if sans_corrige else feuille(co_tex)
    E, C = decouper(t_e), {x['numero']: x for x in decouper(t_c)}
    pe, pc = pages(en_pdf), ({} if sans_corrige else pages(co_pdf))
    meta = None
    chemin_meta = os.path.join(os.path.dirname(__file__), f'meta_{pref.replace("-", "_")}.py')
    if os.path.exists(chemin_meta):
        spec = importlib.util.spec_from_file_location('meta', chemin_meta); meta = importlib.util.module_from_spec(spec); spec.loader.exec_module(meta)
    sys.path.insert(0, os.path.dirname(__file__)); import etiquetage
    try:   # niveau de la feuille, s'il est déjà déclaré dans rubriques/exercices.yaml
        import yaml
        fe_info = next((f for f in yaml.safe_load(open('rubriques/exercices.yaml', encoding='utf-8'))['feuilles'] if f['id'] == fid), {})
    except Exception:
        fe_info = {}
    sortie = []
    for x in E:
        c = C.get(x['numero'])
        if not c and not sans_corrige: sys.stderr.write(f"exercice {x['numero']} : pas de corrigé\n")
        if c and c['etoiles'] != x['etoiles']: sys.stderr.write(f"exercice {x['numero']} : étoiles différentes\n")
        enonce = Conv(pre_e).convertir(x['corps'])
        corrige = Conv(pre_c).convertir(c['corps']) if c else ''
        e = {'id': f"{pref}-{x['numero']:02d}", 'feuille': fid, 'numero': x['numero']}
        if x['titre']: e['titre'] = x['titre']
        e.update({'partie': x['partie'], 'etoiles': x['etoiles'] or ETOILES_SITE.get(f"{pref}-{x['numero']:02d}", 0)})
        if meta: e.update(meta.meta(x['numero'], x['titre'], enonce, corrige, x['etoiles']))
        if meta:   # affinage d'après l'édifice actuel (outils/etiquetage.py), comme outils/reetiqueter.py
            t = {'id': e['id'], 'enonce': enonce, 'corrige': corrige, 'noeuds': e.get('noeuds', []), 'notions': e.get('notions', [])}
            etiquetage.affiner(t, fe_info, fe_info.get('niveau', ''))
            etiquetage.completer(t, [])
            e['noeuds'], e['notions'] = t['noeuds'], t['notions']
        if x['numero'] in src: e['source'] = src[x['numero']]
        if not sortie and fid in TETE_FEUILLE: enonce = TETE_FEUILLE[fid] + '\n\n' + enonce
        e.update({'page_enonce': pe.get(x['numero']), 'page_corrige': pc.get(x['numero']), 'enonce': enonce, 'corrige': corrige})
        sortie.append(e)
    print(vers_yaml(sortie))

def vers_yaml(L):
    def bloc(v): return '|\n' + '\n'.join(('    ' + l) if l.strip() else '' for l in v.split('\n'))
    def sc(v):
        if isinstance(v, list): return '[' + ', '.join(json.dumps(x, ensure_ascii=False) if re.search(r"[:,#'\[\]{}]", str(x)) else str(x) for x in v) + ']'
        if isinstance(v, int): return str(v)
        if v is None: return 'null'
        return json.dumps(v, ensure_ascii=False)
    out = []
    for e in L:
        first = True
        for k, v in e.items():
            pre = '- ' if first else '  '; first = False
            out.append(f'{pre}{k}: ' + (bloc(v) if k in ('enonce', 'corrige') else sc(v)))
    return '\n'.join(out) + '\n'

if __name__ == '__main__': main()
