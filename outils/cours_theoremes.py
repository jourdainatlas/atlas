# Intitulés des théorèmes dans les PDF de cours, pour l'Index du site (domaine À propos – apparence, 21 déc. 2026).
#
# Les cours donnent un intitulé à beaucoup de leurs énoncés, sous l'une de trois formes :
#   « Théorème 4 : Théorème du rang : »      « Proposition 2 : (Identité de Pythagore.) »      « Propriété 3 (formule explicite) : »
# Ce script relève, dans chaque PDF de documents/cours/, ces intitulés avec leur page et la nature du bloc, et écrit
# le tout dans outils/cours-theoremes.json, rangé par fichier PDF avec son empreinte SHA-256 : seul un PDF nouveau ou
# modifié est relu. Il ne trie rien : c'est rendu.mjs qui retient les résultats nommés (« Théorème de Rolle »,
# « Inégalité de Markov », « Bolzano-Weierstrass ») et applique outils/index-theoremes.txt.
# Seuls les intitulés complets sur leur ligne sont relevés : un intitulé coupé en fin de ligne est ignoré, pour
# qu'aucun renvoi de l'Index ne porte un nom tronqué.
#
# Lancé par construire.sh. Sans pdftotext (poppler), le script ne fait rien et le fichier en place sert tel quel.
# Usage : python3 outils/cours_theoremes.py [--tout]            (depuis la racine du dépôt)
import glob, hashlib, json, os, re, shutil, subprocess, sys, unicodedata

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(RACINE, 'outils', 'cours-theoremes.json')
LIG = {'\x1b': 'ff', '\x1c': 'fi', '\x1d': 'fl', '\x1e': 'ffi', '\x1f': 'ffl', 'ﬀ': 'ff', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬃ': 'ffi', 'ﬄ': 'ffl'}
BLOC = r"(Théorème|Proposition|Lemme|Corollaire|Propriété)s?"
FORMES = [re.compile(r"^" + BLOC + r"\s*[\d.]*\s*:\s*\((.+?)\.?\)"),        # Proposition 2 : (Identité de Pythagore.)
          re.compile(r"^" + BLOC + r"\s*[\d.]*\s*\((.+?)\)\s*:"),           # Propriété 3 (formule explicite) :
          re.compile(r"^" + BLOC + r"\s*[\d.]*\s*:\s*(.+?)\s*:$")]          # Théorème 4 : Théorème du rang :


def intitules(fichier):
    texte = subprocess.run(['pdftotext', '-layout', fichier, '-'], capture_output=True, text=True).stdout
    for a, b in LIG.items():
        texte = texte.replace(a, b)
    texte = unicodedata.normalize('NFC', texte).replace('’', "'")
    res = []
    for p, page in enumerate(texte.split('\f'), 1):
        for ligne in page.split('\n'):
            ligne = re.sub(r'\s+', ' ', ligne).strip()
            for forme in FORMES:
                m = forme.match(ligne)
                if m:
                    t = m.group(2).strip()
                    if 3 <= len(t) <= 90 and not re.search(r'[=∈→⩽⩾<>∀∃]', t):
                        res.append([p, m.group(1), t])
                    break
    return res


def main():
    if not shutil.which('pdftotext'):
        print('cours_theoremes : pdftotext absent, outils/cours-theoremes.json gardé tel quel')
        return
    cache = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
    neuf, relus = {}, 0
    for f in sorted(glob.glob(os.path.join(RACINE, 'documents', 'cours', '*', '*.pdf'))):
        cle = os.path.relpath(f, RACINE).replace(os.sep, '/')
        sha = hashlib.sha256(open(f, 'rb').read()).hexdigest()
        if cle in cache and cache[cle].get('sha') == sha and '--tout' not in sys.argv:
            neuf[cle] = cache[cle]
        else:
            neuf[cle] = {'sha': sha, 'intitules': intitules(f)}
            relus += 1
    if neuf != cache:
        with open(CACHE, 'w', encoding='utf-8') as s:
            json.dump(neuf, s, ensure_ascii=False, indent=0, sort_keys=True)
            s.write('\n')
    print(f'cours_theoremes : {len(neuf)} PDF, {relus} relu(s), {sum(len(v["intitules"]) for v in neuf.values())} intitulés')


if __name__ == '__main__':
    main()
