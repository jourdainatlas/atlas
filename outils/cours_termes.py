# Termes définis dans les PDF de cours, pour la recherche globale du site (domaine À propos – apparence).
#
# Convention des cours : le terme que l'on définit est écrit en rouge. Ce script relève, dans chaque PDF de
# documents/cours/, les passages en texte rouge (hors formules), avec leur page, élimine le bruit le plus courant
# (intitulés de théorèmes, consignes, caractères mal codés) et écrit le résultat dans outils/cours-termes.json,
# rangé par fichier PDF avec son empreinte SHA-256 : seul un PDF nouveau ou modifié est relu (la lecture complète
# des 62 PDF prend environ une minute). rendu.mjs en tire site/cours-termes.json, chargé par la recherche globale.
#
# Lancé par construire.sh. Sans pdfplumber, le script ne fait rien et le fichier en place sert tel quel.
# Exclusions à la main : outils/cours-termes-exclus.txt, un terme par ligne, appliquées par rendu.mjs (le cache
# garde tout, pour qu'un terme retiré de la liste revienne sans relire le PDF).
# Usage : python3 outils/cours_termes.py            (depuis la racine du dépôt)
import glob, hashlib, json, os, re, sys, unicodedata

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(RACINE, 'outils', 'cours-termes.json')

ROUGE = lambda c: isinstance(c, (list, tuple)) and len(c) == 3 and c[0] > 0.6 and c[1] < 0.2 and c[2] < 0.2
MATH = ('CMMI', 'CMSY', 'CMEX', 'MSAM', 'MSBM', 'LMMath', 'rsfs', 'eufm', 'CMR')
FIX = {'(cid:27)': 'ff', '(cid:28)': 'fi', '(cid:29)': 'fl', '(cid:30)': 'ffi', '(cid:31)': 'ffl', 'Ø': 'é', 'Ł': 'è',
       '(cid:244)': 'ô', '(cid:238)': 'î', '(cid:226)': 'â', '(cid:251)': 'û', '(cid:231)': 'ç', 'ª': 'ê',
       'ß': 'û', '(cid:224)': 'à'}   # 29 nov. 2026 : deux glyphes des PDF de L3 (l3-pr-08 n'avait aucun terme)
TETE = re.compile(r'^(Théorème|Proposition|Propriété|Corollaire|Lemme|Définition|Méthode|Exemple|Remarque|Attention|Notation|Point méthode|Exercice)\b')
BRUIT = re.compile(r"^(on|l’|l'|le sens|et|est|au|en|après|avant|toujours|à|ce|cette|il|elle|ils|du signe|qui|que)\b"
                   r"|^(ajoutant|retranchant|multipliant|divisant|additionnant|soustrayant|change|avec|décide|multiplier)$"
                   r"|\(cid:|^les deux ", re.I)
STOP = set('et ou non si on la le les un une de des du à au aux par pour dans sur est sont ne pas car donc alors'.split())
# « D.?.?nition » : dans certains PDF de L3 la ligature « fi » est perdue (« Dénition »)
DEFINITION = re.compile(r'D(?:.fi|.?.?)nition')
INTITULE = re.compile(r'(Définition|D.?.?.?nition|Théorème|Th.or.me|Proposition|Propriété|Exemple|Remarque|Méthode|Corollaire|Lemme)')


def fixe(t):
    # 2 déc. 2026 : les intitulés aussi (« DØ(cid:28)nition » des PDF de M1 n'était pas reconnu : aucun terme défini)
    for a, b in FIX.items():
        t = t.replace(a, b)
    return t


def nettoie(t):
    for a, b in FIX.items():
        t = t.replace(a, b)
    t = unicodedata.normalize('NFC', t)
    t = re.sub(r'\b(sous|semi|demi|quasi|non|anti|auto|contre|pseudo|multi)- (\w)', r'\1-\2', t, flags=re.I)   # trait d'union gardé
    t = re.sub(r'(\w)- (\w)', r'\1\2', t)                 # césure de fin de ligne
    t = re.sub(r'\s+', ' ', t).strip(' :;,.()=’\'')
    return re.sub(r"\s+(de|du|d’|d')$", '', t)


# 2 déc. 2026 (proposition de l'auteur) : double identification. Un mot rouge hors d'un bloc « Définition » compte
# aussi comme défini quand la phrase qui le contient le définit : « on appelle … », « … est dite … », « … s'appelle … »,
# « f est ouverte si … ». Un rouge d'insistance (« déterminent ») ne l'est donc pas.
def _plat(t):
    t = unicodedata.normalize('NFKD', fixe(t).replace('’', "'"))
    t = ''.join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r'\s+', ' ', re.sub(r'(\w)-\s+(\w)', r'\1\2', t))

AVANT_DEF = re.compile(r"(on (l'|les )?appelle|appel(e|ee|es|ees)|s'appellent?|on (le |la |les )?(dit|nomme|qualifie|definit)"
                       r"|(est|sont) (alors )?(dit|dite|dits|dites|nomme|nommee|nommes|nommees|qualifie|qualifiee|qualifies|qualifiees)"
                       r"|se di(t|sent)|on parle d[e']|par definition|on (le |la |les )?note)[^.;:]{0,100}$")
APRES_DEF = re.compile(r"^[^.;]{0,12}\b(si|lorsque|quand|s'il|s'ils|s'elle|s'elles|des que)\b")
COPULE = re.compile(r"\b(est|sont|soit|soient)( (un|une|des|dit|dite|dits|dites))? $")
DEBUT = re.compile(r"(^|\b(un|une|des|le|la|les|l')) ?$")          # le terme ouvre la phrase…
EST_UN = re.compile(r"^[^.;:]{0,30}?\b(est|sont) (alors )?(un|une|des|le|la|l'|les|de la forme|celui|celle|ceux|celles)\b")  # … « est une … »
ATTRIBUT = re.compile(r"\b(est|sont) (alors )?(un|une|le|la|l'|les|des) $")         # « x est alors un antécédent de y »
DEFINI_PAR = re.compile(r"^[^.;]{0,20}\bdefini(e|s|es)? (par|comme)\b")


def phrase_definit(texte, terme):
    t = _plat(terme)
    if len(t) < 3:
        return False
    for m in re.finditer(re.escape(t), texte):
        debut = max(texte.rfind('. ', 0, m.start()), texte.rfind('; ', 0, m.start()))
        avant, apres = texte[debut + 1:m.start()], texte[m.end():m.end() + 60]
        if AVANT_DEF.search(avant):
            return True
        if COPULE.search(avant[-30:]) and APRES_DEF.search(apres):
            return True
        if DEBUT.search(avant) and EST_UN.match(apres):
            return True
        if ATTRIBUT.search(avant[-30:]) and re.match(r"^ (de|d') ", apres):
            return True
        if DEFINI_PAR.match(apres):
            return True
    return False


def extraire(fichier):
    import pdfplumber
    termes = []
    with pdfplumber.open(fichier) as pdf:
        for i, pg in enumerate(pdf.pages):
            intit = [(w['top'], t) for w in pg.extract_words() for t in [fixe(w['text'])] if INTITULE.match(t)]
            texte = _plat(pg.extract_text(x_tolerance=1.2) or '')
            cur, last, y = '', None, None

            def pousse():
                t = nettoie(cur)
                if (t and not TETE.match(t) and not BRUIT.search(t) and len(t) >= 3 and t.lower() not in STOP
                        and re.search(r'[a-zà-ÿ]{3}', t) and len(t.split()) <= 7):
                    avant = [x for x in intit if x[0] <= y + 2]
                    bloc = bool(avant) and DEFINITION.match(avant[-1][1]) is not None
                    termes.append({'t': t, 'p': i + 1, 'def': bloc or phrase_definit(texte, t)})

            for ch in pg.chars:
                if ROUGE(ch.get('non_stroking_color')) and not ch['fontname'].split('+')[-1].startswith(MATH):
                    if last is not None and (abs(ch['top'] - last['top']) > 3 or ch['x0'] - last['x1'] > 1.2):
                        cur += ' '
                    if not cur:
                        y = ch['top']
                    cur += ch['text']
                    last = ch
                elif ch['text'].strip():
                    if cur.strip():
                        pousse()
                    cur, last = '', None
            if cur.strip():
                pousse()
    vus, uniq = set(), []
    for x in termes:
        if x['t'].lower() not in vus:
            vus.add(x['t'].lower())
            uniq.append(x)
    return uniq


def main():
    try:
        import pdfplumber  # noqa: F401
    except ImportError:
        print('cours_termes : pdfplumber absent, outils/cours-termes.json gardé tel quel')
        return
    cache = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
    neuf, relus = {}, 0
    for f in sorted(glob.glob(os.path.join(RACINE, 'documents', 'cours', '*', '*.pdf'))):
        cle = os.path.relpath(f, RACINE).replace(os.sep, '/')
        sha = hashlib.sha256(open(f, 'rb').read()).hexdigest()
        if cle in cache and cache[cle].get('sha') == sha and '--tout' not in sys.argv:
            neuf[cle] = cache[cle]
        else:
            neuf[cle] = {'sha': sha, 'termes': extraire(f)}
            relus += 1
    if neuf != cache:
        with open(CACHE, 'w', encoding='utf-8') as s:
            json.dump(neuf, s, ensure_ascii=False, indent=0, sort_keys=True)
    n = sum(len(v['termes']) for v in neuf.values())
    print(f'cours_termes : {len(neuf)} PDF, {n} termes ({relus} PDF relus)')


if __name__ == '__main__':
    main()
