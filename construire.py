#!/usr/bin/env python3
"""Construction de l'atlas, étape 1 : lecture et vérification du contenu, mise en page des graphes.

Lit contenu/*.yaml, vérifie la cohérence de l'ensemble, calcule la disposition de chaque
graphe et écrit construction/donnees.json, que rendu.mjs transforme ensuite en page HTML.

Vérifications bloquantes (le script s'arrête sur erreur) :
  - identifiants uniques, natures et familles connues ;
  - arêtes entre nœuds existants d'un même graphe, graphes sans cycle ;
  - chaque nœud « sous » renvoie à un graphe dont il est le conteneur, et réciproquement ;
  - cohérence entre niveaux : chaque entrée d'un sous-graphe est un ancêtre du conteneur
    dans le graphe parent, et chaque parent direct du conteneur figure parmi les entrées ;
  - tout terme [[id]] et tout lien {{id|...}} renvoie à une entrée existante ;
  - un lien {{id|...}} dans un texte, un énoncé ou une démonstration renvoie à un nœud antérieur ;
  - aucune arête tracée ne traverse un nœud ;
  - résultats admis : chaque mention est déclarée dans le champ « admis » de sa fiche (ci-dessous) ;
  - exemples du lexique (contenu/exemples/<theorie>.yaml) : terme connu, rangé dans le fichier de sa théorie,
    une seule fois ; schémas nommés lex-<id>-<k>, avec légende ; mêmes renvois et même ordre que les définitions.
Avertissements : termes du lexique jamais employés, arêtes redondantes non tracées, admis hors cadre
dans un énoncé, une démonstration ou un texte.

Champ « admis » d'une fiche (31 oct. 2026) : liste facultative d'entrées
    - lieu: texte | enonce | preuve | choix | remarque     champ où figure la mention
      statut: aval | ailleurs | hors-cadre | a-faire | cite
      objet: courte phrase (formules et liens permis) qui dit ce qui est admis
      renvoi: <id de fiche>                              obligatoire pour aval, ailleurs, cite ; interdit sinon
      employe: false                                     facultatif, cite seulement : l'admis cité est
                                                         nommé sans être employé (« non employé »)
  aval        démontré plus loin, en aval dans l'ordre global (ORDRE), faute d'ingrédients en amont ;
              la fiche de renvoi n'a elle-même aucun admis (hors citations) en énoncé, preuve ou texte ;
  ailleurs    démontré dans une branche parallèle, ni en amont ni en aval (même condition sur le renvoi) ;
  hors-cadre  résultat que l'atlas ne démontrera pas (permis partout ; avertissement en énoncé, preuve, texte) ;
  a-faire     lacune réelle, à combler ;
  cite        la mention rappelle un admis porté par la fiche de renvoi, qui doit avoir une entrée d'un autre
              statut (renvoi à la fiche elle-même permis : rappel d'un admis déclaré à un autre lieu).
Une mention est un mot entier « admis », « admise » ou « admises », sans égard à la casse, dans texte,
enonce, preuve, choix ou une remarque. Chaque lieu porte au moins autant d'entrées que de mentions, et
toute entrée doit répondre à une mention de son lieu. Un admis formulé autrement (« n'est pas démontré
ici », « on admet ») est récrit avec le mot « admis ». Une citation est périmée (erreur) si l'admis cité
est démontré en amont du citant. Un lien {{x|…}} d'un énoncé ou d'une preuve vers une fiche x qui admet
un résultat dans son énoncé ou sa preuve exige une entrée de lieu enonce ou preuve dans la fiche citante,
sauf si celle-ci est la démonstration de l'admis, la contient, ou vient après elle. Il n'y a pas de statut « historique » :
une phrase qui relate un admis levé est récrite en renvoi à la démonstration, sans le mot « admis ».
L'inventaire (sortie['admis']) alimente la page « État de l'édifice » (gabarit : etatEdifice).
Signe † (graphes intérieurs et titre de fiche) : une fiche le porte si son résultat n'est pas entièrement
démontré à cet endroit, c'est-à-dire si l'une de ses entrées de lieu texte, enonce ou preuve est d'un statut
autre que cite, ou bien est une citation employée (sans employe: false) d'une fiche qui porte elle-même le
signe pour un admis que la fiche citante ne démontre pas (elle n'est ni sa démonstration ni son conteneur).
Les théories du graphe principal ne le portent pas. Les entrées retenues sont marquées 'signe' dans
l'inventaire ; le nœud porte le booléen 'admis' (comme 'choix' pour ⋆).
"""
import os, glob, json, re, sys, hashlib
from collections import defaultdict
import networkx as nx
import yaml
import random
from bisect import bisect_right

NATURES = {'théorie', 'chapitre', 'axiome', 'définition', 'théorème',
           'proposition', 'lemme', 'corollaire'}
NUMEROTEES = ['définition', 'proposition', 'lemme', 'théorème', 'corollaire']
FAMILLES = {'fond', 'ord', 'alg', 'top', 'ana', 'geo', 'ari', 'mix', 'n', 'z', 'q', 'r', 'c'}
NOMBRES = {'n', 'z', 'q', 'r', 'c'}
CHAMPS_TEXTE = ['texte', 'enonce', 'preuve', 'choix']

erreurs, avertissements = [], []
def erreur(m): erreurs.append(m)
def avert(m): avertissements.append(m)

# ------------------------------------------------------------------ lecture
lexique = yaml.safe_load(open('contenu/lexique.yaml', encoding='utf-8'))
graphes = [yaml.safe_load(open(f, encoding='utf-8'))
           for f in sorted(glob.glob('contenu/*.yaml')) if not f.endswith('lexique.yaml')]

lex = {}
for e in lexique:
    if e['id'] in lex: erreur(f"lexique : id en double « {e['id']} »")
    lex[e['id']] = e

noeuds, G = {}, {}
for g in graphes:
    G[g['graphe']] = g
    g.setdefault('entrees', {})
    for n in g['noeuds']:
        if n['id'] in noeuds: erreur(f"nœud en double « {n['id']} »")
        n['graphe'] = g['graphe']
        n.setdefault('famille', 'mix')
        n.setdefault('titre', n['etiquette'])
        n.setdefault('remarques', [])
        if n['nature'] not in NATURES: erreur(f"{n['id']} : nature inconnue « {n['nature']} »")
        if n['famille'] not in FAMILLES: erreur(f"{n['id']} : famille inconnue « {n['famille']} »")
        noeuds[n['id']] = n

racines = [g for g in graphes if g['conteneur'] is None]
if len(racines) != 1: erreur("il faut exactement un graphe sans conteneur")

# ------------------------------------------------------------------ graphes
D, R = {}, {}   # graphe déclaré, réduction transitive
for g in graphes:
    gid, ids = g['graphe'], [n['id'] for n in g['noeuds']]
    d = nx.DiGraph(); d.add_nodes_from(ids)
    for a, b in g['aretes']:
        for x in (a, b):
            if x not in ids: erreur(f"[{gid}] arête {a}->{b} : « {x} » n'est pas un nœud de ce graphe")
        d.add_edge(a, b)
    if not nx.is_directed_acyclic_graph(d):
        erreur(f"[{gid}] cycle : {nx.find_cycle(d)}"); continue
    D[gid] = d
    R[gid] = nx.transitive_reduction(d); R[gid].add_nodes_from(ids)
    retirees = sorted(set(d.edges()) - set(R[gid].edges()))
    if retirees: avert(f"[{gid}] arêtes redondantes non tracées : {retirees}")

# ------------------------------------------------------------------ niveaux
for n in noeuds.values():
    if 'sous' in n:
        s = n['sous']
        if s not in G: erreur(f"{n['id']} : sous-graphe « {s} » introuvable")
        elif G[s]['conteneur'] != n['id']: erreur(f"{n['id']} : le graphe « {s} » a pour conteneur {G[s]['conteneur']}")
for g in graphes:
    k = g['conteneur']
    if k is None: continue
    if k not in noeuds: erreur(f"[{g['graphe']}] conteneur « {k} » inconnu"); continue
    if noeuds[k].get('sous') != g['graphe']: erreur(f"[{g['graphe']}] le nœud {k} ne pointe pas vers ce graphe")
    P = noeuds[k]['graphe']; g['parent'] = P
    if P not in D: continue
    anc = nx.ancestors(D[P], k)
    for e, cibles in g['entrees'].items():
        if e not in noeuds or noeuds[e]['graphe'] != P:
            erreur(f"[{g['graphe']}] entrée « {e} » absente du graphe parent {P}")
        elif e not in anc:
            erreur(f"[{g['graphe']}] entrée « {e} » : ce n'est pas un ancêtre de {k} dans {P}")
        for c in cibles:
            if c not in D[g['graphe']]: erreur(f"[{g['graphe']}] entrée {e} -> {c} : cible inconnue")
    for p in D[P].predecessors(k):
        if p not in g['entrees']:
            erreur(f"[{g['graphe']}] {p} est un parent direct de {k} dans {P} mais n'est pas une entrée")

# ------------------------------------------------------------------ références
RE_TERME = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]')
RE_LIEN = re.compile(r'\{\{([^}|]+)\|[^}]*\}\}')
RE_LEX = re.compile(r'\\lex\{([^}]+)\}')          # notation du lexique dans une formule
# Exemples du lexique : phrase qui contient un renvoi {{x|…}} (RE_LIEN) et mots qui l'annoncent comme une ouverture vers la suite.
RE_ANNONCE = re.compile(r"\b(?:plus loin|montrera|montreront|établira|établiront|verra|verrons|sera (?:démontré|établi|vu|défini)e?s?"
                        r"|seront (?:démontré|établi|vu|défini)e?s|chapitre suivant|par la suite)\b", re.I)
def phrase_de(texte, pos):
    """Phrase de texte qui contient la position pos : du dernier « . », « ! », « ? » ou paragraphe hors formule
    qui précède pos jusqu'au suivant (les formules sont masquées pour que leurs points ne coupent pas)."""
    masque = re.sub(r'\$\$.+?\$\$|\$[^$]+\$', lambda m: 'x' * len(m.group(0)), texte, flags=re.S)
    fins = [m.end() for m in re.finditer(r'[.!?](?=\s)|\n\s*\n', masque)]
    debut = max([f for f in fins if f <= pos], default=0)
    fin = min([f for f in fins if f > pos], default=len(texte))
    return texte[debut:fin]

def termes(texte):
    """Termes du lexique employés : [[id]] dans le texte, \\lex{id}{...} dans les formules."""
    return RE_TERME.findall(texte) + RE_LEX.findall(texte)

def mentionne(texte, t):
    return f'[[{t}]' in texte or f'[[{t}|' in texte or f'\\lex{{{t}}}' in texte
emplois = defaultdict(set)

def textes(n):
    for c in CHAMPS_TEXTE:
        if n.get(c): yield n[c]
    yield from n['remarques']

RE_MATHS = re.compile(r'\$\$(.+?)\$\$|\$([^$]+)\$', re.S)
RE_INTERVALLE = re.compile(r'(?:^|[\s(,;]|\\[,;!]|\\in)\]-')

def verifie_typo(texte, ou):
    # Intervalle ouvert à gauche dont la borne commence par un moins : « ]{-1}, 1[ » et non « ]-1, 1[ »,
    # que KaTeX lit comme « ] − 1 » (moins binaire, espacé). Convention d'aération, mémo §34.
    for a, b in RE_MATHS.findall(texte):
        if RE_INTERVALLE.search(a or b):
            erreur(f"{ou} : intervalle « ]-… » dans « {(a or b).strip()[:40]} » : écrire « ]{{-…}} »")

def verifie_refs(texte, ou, lieu=None):
    for t in termes(texte):
        if t not in lex: erreur(f"{ou} : terme inconnu [[{t}]]")
        elif lieu: emplois[t].add(lieu)
    for t in RE_LIEN.findall(texte):
        if t not in noeuds: erreur(f"{ou} : lien vers un nœud inconnu {{{{{t}}}}}")

# ------------------------------------------------------------------ exemples du lexique
# Rangés par théorie (5 nov. 2026, mémo de l'édifice § 111) : contenu/exemples/<theorie>.yaml, un fichier par
# théorie de premier niveau (nœud du graphe racine) ; « theorie » est celle qui contient, à une profondeur
# quelconque, le nœud defini_dans du terme. Chaque fichier : exemples: → {id du terme: [texte, …]}. Ainsi plusieurs
# rédacteurs travaillent en parallèle, chacun dans son fichier. Un schéma d'exemple s'appelle lex-<id>-<k>
# (k : numéro de l'exemple), suivi de -b, -c… s'il y en a plusieurs dans le même exemple.
class _ChargeurSansDoublon(yaml.SafeLoader):
    """yaml.safe_load garde silencieusement la dernière de deux clés égales : ici, c'est une erreur."""
def _table_sans_doublon(chargeur, noeud, deep=False):
    vues = set()
    for k, _ in noeud.value:
        cle = chargeur.construct_object(k, deep=deep)
        if cle in vues:
            raise yaml.constructor.ConstructorError(None, None, f"clé en double « {cle} »", k.start_mark)
        vues.add(cle)
    return chargeur.construct_mapping(noeud, deep)
_ChargeurSansDoublon.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _table_sans_doublon)
def theorie_de(v):
    """Théorie de premier niveau (nœud du graphe racine) qui contient le nœud v ; None si la chaîne est rompue."""
    vus = set()
    while v in noeuds and v not in vus:
        vus.add(v)
        g = noeuds[v]['graphe']
        if g in G and G[g]['conteneur'] is None: return v
        v = G[g]['conteneur'] if g in G else None
    return None
THEORIES = {n['id'] for g in graphes if g['conteneur'] is None for n in g['noeuds']}
RE_SCHEMA_EX = re.compile(r'```schema ([\w-]+)\n([\s\S]*?)\n\s*```')
lieu_exemples = {}                                  # id du terme → fichier qui porte ses exemples
for e in lex.values():
    if 'exemples' in e:
        th = theorie_de(e.get('defini_dans'))
        erreur(f"lexique/{e['id']} : les exemples ne sont plus dans lexique.yaml ; les ranger dans contenu/exemples/{th or '<theorie>'}.yaml")
    e['exemples'] = []
for f in sorted(glob.glob('contenu/exemples/*')):
    th = os.path.basename(f)[:-5] if f.endswith('.yaml') else None
    if th not in THEORIES:
        erreur(f"{f} : le nom doit être celui d'une théorie du graphe racine (<theorie>.yaml : {', '.join(sorted(THEORIES))})"); continue
    try:
        donnees = yaml.load(open(f, encoding='utf-8'), Loader=_ChargeurSansDoublon) or {}
    except yaml.YAMLError as x:
        erreur(f"{f} : YAML illisible : {x}"); continue
    if not isinstance(donnees, dict) or set(donnees) - {'exemples'}:
        erreur(f"{f} : une seule clé attendue, « exemples: »"); continue
    table = donnees.get('exemples') or {}
    if not isinstance(table, dict):
        erreur(f"{f} : « exemples » doit associer à chaque id de terme une liste de textes"); continue
    for t, ex in table.items():
        ou = f"{f} : {t}"
        if t not in lex:
            erreur(f"{ou} : terme inconnu du lexique"); continue
        if t in lieu_exemples:
            erreur(f"{ou} : exemples déjà donnés dans {lieu_exemples[t]}"); continue
        lieu_exemples[t] = f
        bon = theorie_de(lex[t].get('defini_dans'))
        if bon is None:
            erreur(f"{ou} : la théorie du nœud {lex[t].get('defini_dans')} est introuvable (chaîne de graphes rompue) ; exemples non rangés"); continue
        if bon != th:
            erreur(f"{ou} : terme défini au nœud {lex[t]['defini_dans']}, de la théorie {bon} ; le ranger dans contenu/exemples/{bon}.yaml")
        if not (isinstance(ex, list) and ex and all(isinstance(x, str) and x.strip() for x in ex)):
            erreur(f"{ou} : il faut une liste non vide de textes (« - | » puis le texte)"); continue
        lex[t]['exemples'] = ex
        for k, x in enumerate(ex):
            for m in RE_SCHEMA_EX.finditer(x):
                if not re.fullmatch(rf'lex-{re.escape(t)}-{k + 1}(?:-[b-z])?', m.group(1)):
                    erreur(f"lexique/{t}/exemple {k + 1} : schéma « {m.group(1)} » ; nom attendu lex-{t}-{k + 1} (puis -b, -c…)")
                if not m.group(2).strip():
                    erreur(f"lexique/{t}/exemple {k + 1} : schéma {m.group(1)} sans légende")
# Schémas d'exemples dessinés mais employés nulle part (souvent un renumérotage oublié) : avertissement.
noms_ex = {m.group(1) for e in lex.values() for x in e['exemples'] for m in RE_SCHEMA_EX.finditer(x)}
for f in sorted(glob.glob('contenu/schemas/lex-*.svg')):
    if os.path.basename(f)[:-4] not in noms_ex: avert(f"{f} : schéma d'exemple employé dans aucun exemple")

for n in noeuds.values():
    for t in textes(n): verifie_refs(t, n['id'], n['id']); verifie_typo(t, n['id'])
for e in lex.values():
    verifie_refs(e['definition'], f"lexique/{e['id']}"); verifie_typo(e['definition'], f"lexique/{e['id']}")
    # Exemples : deux ou trois en principe, mêmes contrôles que la définition ; ils ne comptent pas comme
    # emplois du terme (ils ne sont visibles que dans l'onglet Lexique).
    ex = e['exemples']
    for k, x in enumerate(ex):
        verifie_refs(x, f"lexique/{e['id']}/exemple {k + 1}"); verifie_typo(x, f"lexique/{e['id']}/exemple {k + 1}")
    if ex and not 2 <= len(ex) <= 3:
        avert(f"lexique/{e['id']} : {len(ex)} exemple(s), deux ou trois attendus")
for t in lex:
    if not emplois[t]:
        cites = [e['id'] for e in lex.values() if mentionne(e['definition'], t)]
        if not cites: avert(f"lexique : « {t} » n'est employé nulle part")

# ------------------------------------------------------------------ ordre d'apparition des notions
# Ordre global de l'atlas : arêtes de chaque graphe, entrées des sous-graphes ; chaque nœud
# intérieur vient après les parents de son conteneur et avant le conteneur lui-même (ce qui
# dépend d'une théorie dépend de tout son contenu).
# Un terme du lexique est défini au nœud indiqué par « defini_dans » ; on ne peut l'employer,
# dans un texte, un énoncé ou une démonstration, qu'en ce nœud ou après lui. Les remarques et
# les notes sur le choix peuvent renvoyer en avant : ces renvois sont seulement signalés.
ORDRE = nx.DiGraph(); ORDRE.add_nodes_from(noeuds)
for d in D.values(): ORDRE.add_edges_from(d.edges())
for g in graphes:
    for e, cibles in g['entrees'].items():
        for c in cibles: ORDRE.add_edge(e, c)
    if g['conteneur']:
        k = g['conteneur']
        P = noeuds[k]['graphe']
        # Parents du conteneur : ses prédécesseurs dans son graphe, et les entrées de ce graphe qui le visent
        # (30 oct. 2026 : un chapitre peut n'être alimenté que par des entrées, comme galois-representations).
        amont = list(D[P].predecessors(k)) + [e for e, cs in G[P].get('entrees', {}).items() if k in cs]
        for n in g['noeuds']:
            ORDRE.add_edge(n['id'], k)                 # le contenu précède son conteneur...
            for p in amont:
                ORDRE.add_edge(p, n['id'])             # ...et suit les parents de ce conteneur
if not nx.is_directed_acyclic_graph(ORDRE):
    erreur(f"ordre global : cycle {nx.find_cycle(ORDRE)}")
avant = {v: nx.ancestors(ORDRE, v) | {v} for v in noeuds} if not erreurs else {}
renvois = []
for t, e in lex.items():
    if e.get('defini_dans') not in noeuds:
        erreur(f"lexique/{t} : « defini_dans » absent ou inconnu ({e.get('defini_dans')})")
    for v in e.get('voir', []):
        if v not in lex: erreur(f"lexique/{t} : « voir » renvoie au terme inconnu {v}")
if avant and not erreurs:
    for n in noeuds.values():
        for champ in ['texte', 'enonce', 'preuve']:
            for t in termes(n.get(champ) or ''):
                d = lex[t]['defini_dans']
                if d not in avant[n['id']]:
                    erreur(f"{n['id']}/{champ} emploie « {t} », défini plus loin, au nœud {d}")
            for t in RE_LIEN.findall(n.get(champ) or ''):
                if t in noeuds and t not in avant[n['id']]:
                    erreur(f"{n['id']}/{champ} renvoie au nœud {t}, qui vient plus loin ou ailleurs")
        for txt in n['remarques'] + ([n['choix']] if n.get('choix') else []):
            for t in termes(txt):
                if lex[t]['defini_dans'] not in avant[n['id']]:
                    renvois.append(f"{n['id']} → {t}")
    for t, e in lex.items():
        d = e['defini_dans']
        for t2 in termes(e['definition']):
            d2 = lex[t2]['defini_dans']
            if d2 not in avant[d]:
                erreur(f"lexique/{t} (défini au nœud {d}) emploie « {t2} », défini plus loin, au nœud {d2}")
        if not any(mentionne(x, t) for x in textes(noeuds[d])):
            avert(f"lexique/{t} : le nœud {d}, où il est défini, ne le mentionne pas")
        # Exemples : un terme [[t2]] ou \lex{t2} doit être défini en amont du nœud du terme (ou en ce nœud) ;
        # un renvoi {{x|…}} vers un nœud qui n'est pas en amont n'ouvre vers la suite que si sa phrase l'annonce
        # (« Plus loin », « montrera »…), sinon avertissement.
        # Ouverture (renvoi annoncé vers un nœud hors amont) : au plus un exemple par terme, le dernier (décision du 4 nov. 2026).
        ouvertures = [k for k, x in enumerate(e.get('exemples') or [])
                      if any(m.group(1) in noeuds and m.group(1) not in avant[d] for m in RE_LIEN.finditer(x))]
        if len(ouvertures) > 1 or (ouvertures and ouvertures[0] != len(e['exemples']) - 1):
            avert(f"lexique/{t} : ouverture vers l'aval dans les exemples {[k + 1 for k in ouvertures]} ; une seule, dans le dernier")
        for k, x in enumerate(e.get('exemples') or []):
            ou = f"lexique/{t}/exemple {k + 1} (défini au nœud {d})"
            for t2 in termes(x):
                d2 = lex[t2]['defini_dans']
                if d2 not in avant[d]:
                    erreur(f"{ou} emploie « {t2} », défini plus loin ou ailleurs, au nœud {d2}")
            for m in RE_LIEN.finditer(x):
                v = m.group(1)
                if v in noeuds and v not in avant[d] and not RE_ANNONCE.search(phrase_de(x, m.start())):
                    avert(f"{ou} renvoie au nœud {v}, qui n'est pas en amont, sans l'annoncer (« Plus loin… »)")
    if renvois: avert(f"renvois en avant dans les remarques ({len(renvois)}) : " + ', '.join(sorted(renvois)))

# ------------------------------------------------------------------ résultats admis
# Schéma et règles : voir l'en-tête. Le lieu « remarque » couvre toutes les remarques de la fiche.
RE_ADMIS = re.compile(r'\b(?:admis|admise|admises)\b', re.I)
LIEUX_ADMIS = ['texte', 'enonce', 'preuve', 'choix', 'remarque']
PRINCIPAUX = {'texte', 'enonce', 'preuve'}
STATUTS_ADMIS = {'aval', 'ailleurs', 'hors-cadre', 'a-faire', 'cite'}
def mentions_admis(n):
    """Nombre de mentions par lieu."""
    compte = defaultdict(int)
    for c in ['texte', 'enonce', 'preuve', 'choix']:
        compte[c] += len(RE_ADMIS.findall(n.get(c) or ''))
    compte['remarque'] = sum(len(RE_ADMIS.findall(r)) for r in n['remarques'])
    return {c: k for c, k in compte.items() if k}
def propres(n, lieux=None):
    """Entrées qui portent un admis (toutes sauf les citations), éventuellement restreintes à des lieux."""
    return [a for a in n.get('admis') or [] if a.get('statut') != 'cite' and (lieux is None or a.get('lieu') in lieux)]
def contenants(v):
    """Conteneurs successifs de la fiche v (chapitre, théorie…), jusqu'au graphe racine."""
    c, g = [], noeuds[v]['graphe']
    while G[g]['conteneur']: c.append(G[g]['conteneur']); g = noeuds[G[g]['conteneur']]['graphe']
    return c
def demontre_par(v, r):
    """v est la fiche de démonstration r, ou l'un de ses conteneurs."""
    return v == r or v in contenants(r)
for n in noeuds.values():
    v, ent = n['id'], n.get('admis') or []
    if not isinstance(ent, list): erreur(f"{v} : « admis » doit être une liste"); continue
    vus = mentions_admis(n)
    for k, a in enumerate(ent):
        ou = f"{v}/admis {k + 1}"
        if not isinstance(a, dict): erreur(f"{ou} : entrée mal formée"); continue
        for cle in set(a) - {'lieu', 'statut', 'objet', 'renvoi', 'employe'}: erreur(f"{ou} : clé inconnue « {cle} »")
        lieu, st, r = a.get('lieu'), a.get('statut'), a.get('renvoi')
        if 'employe' in a and (a['employe'] is not False or st != 'cite'):
            erreur(f"{ou} : « employe » ne prend que la valeur false, pour une citation")
        if lieu not in LIEUX_ADMIS: erreur(f"{ou} : lieu inconnu « {lieu} » ({', '.join(LIEUX_ADMIS)})"); continue
        if st not in STATUTS_ADMIS: erreur(f"{ou} : statut inconnu « {st} » ({', '.join(sorted(STATUTS_ADMIS))})"); continue
        if not isinstance(a.get('objet'), str) or not a['objet'].strip(): erreur(f"{ou} : objet absent")
        else: verifie_refs(a['objet'], ou); verifie_typo(a['objet'], ou)
        if lieu not in vus: erreur(f"{ou} : aucune mention « admis » dans le lieu « {lieu} » de la fiche")
        if st in ('aval', 'ailleurs', 'cite'):
            if r not in noeuds: erreur(f"{ou} : statut {st}, renvoi absent ou inconnu ({r})"); continue
        elif r is not None: erreur(f"{ou} : statut {st}, renvoi interdit ({r})"); continue
        if st == 'hors-cadre' and lieu in PRINCIPAUX:
            avert(f"{ou} : admis hors cadre dans « {lieu} » ({a.get('objet', '')[:60]})")
        if r is None: continue
        if st == 'cite':
            if r == v:
                if not [b for b in propres(n) if b.get('lieu') != lieu]:
                    erreur(f"{ou} : rappel d'un admis de la fiche elle-même, mais aucun autre lieu n'en déclare")
            elif not propres(noeuds[r]):
                erreur(f"{ou} : cite {r}, qui ne déclare aucun admis (périmé ? écrire un renvoi à la démonstration)")
            elif avant:
                # Citation périmée : l'admis cité est démontré en amont du citant (sauf si le citant est cette
                # démonstration ou la contient).
                for d_ in sorted({b.get('renvoi') for b in propres(noeuds[r]) if b.get('statut') in ('aval', 'ailleurs')} - {None}):
                    if d_ in noeuds and d_ in avant[v] and not demontre_par(v, d_):
                        erreur(f"{ou} : cite {r}, dont l'admis est démontré à {d_}, en amont de {v} : écrire un renvoi à la démonstration")
            continue
        if r == v: erreur(f"{ou} : renvoi à la fiche elle-même"); continue
        if avant:
            if v in avant[r] and st == 'ailleurs': erreur(f"{ou} : {r} est en aval de {v} : statut aval")
            if r in avant[v]: erreur(f"{ou} : {r} est en amont de {v} : l'admis est périmé, écrire un renvoi à la démonstration")
            elif st == 'aval' and v not in avant[r]: erreur(f"{ou} : {r} n'est pas en aval de {v} (statut ailleurs ?)")
        if propres(noeuds[r], PRINCIPAUX):
            erreur(f"{ou} : la fiche de renvoi {r} admet elle-même un résultat dans son énoncé, sa preuve ou son texte")
    declares = defaultdict(int)
    for a in ent:
        if isinstance(a, dict): declares[a.get('lieu')] += 1
    for lieu, k in sorted(vus.items()):
        if declares[lieu] < k:
            erreur(f"{v} : {k} mention(s) « admis » dans « {lieu} », mais {declares[lieu]} entrée(s) de ce lieu dans le champ admis")
# Signe † : entrées de lieu principal qui font que le résultat de la fiche n'est pas entièrement démontré à
# cet endroit (voir l'en-tête). Chaque entrée retenue est accompagnée de ses origines : les entrées propres
# (non citées) d'où vient l'admis, au bout de la chaîne des citations, avec leur renvoi. Une citation compte
# s'il lui reste une origine que la fiche citante ne démontre pas (elle n'en est ni la démonstration ni le
# conteneur) ; les rappels d'un admis de la fiche elle-même ne comptent pas (l'entrée propre décide).
def entrees_signe(v, pile=()):
    n, res = noeuds[v], []
    for a in n.get('admis') or []:
        if not isinstance(a, dict) or a.get('lieu') not in PRINCIPAUX: continue
        if a.get('statut') != 'cite': res.append((a, [a])); continue
        r = a.get('renvoi')
        if a.get('employe') is False or r == v or r not in noeuds or r in pile: continue
        orig = [b for _, os_ in entrees_signe(r, pile + (v,)) for b in os_
                if not (b.get('statut') in ('aval', 'ailleurs') and demontre_par(v, b.get('renvoi')))]
        if orig: res.append((a, list({id(b): b for b in orig}.values())))
    return res
for n in noeuds.values():
    n['_signe_brut'] = entrees_signe(n['id'])
    n['_signe'] = [a for a, _ in n['_signe_brut']] if n['graphe'] != racines[0]['graphe'] else []

# Transmission : un lien {{x|…}} dans un énoncé ou une preuve vers une fiche x qui admet un résultat dans son
# énoncé ou sa preuve, directement ou par une citation (x porte alors le signe † par cet énoncé ou cette
# preuve), exige dans la fiche citante une entrée de lieu enonce ou preuve (cite, aval, ailleurs…).
# Exceptions : la fiche citante est la démonstration de cet admis ou la contient, ou cette démonstration est
# en amont de la fiche citante (l'admis y est alors levé). Les admis à faire ou hors cadre n'ont pas d'exception.
if avant:
    for n in noeuds.values():
        v = n['id']
        if any(a.get('lieu') in ('enonce', 'preuve') for a in n.get('admis') or [] if isinstance(a, dict)): continue
        for x in sorted({t for c in ('enonce', 'preuve') for t in RE_LIEN.findall(n.get(c) or '')}):
            if x == v or x not in noeuds: continue
            origines = propres(noeuds[x], {'enonce', 'preuve'}) + [
                b for a, os_ in noeuds[x]['_signe_brut'] if a.get('lieu') in ('enonce', 'preuve') for b in os_]
            for b in origines:
                d_ = b.get('renvoi')
                if d_ in noeuds and (demontre_par(v, d_) or d_ in avant[v]): continue
                erreur(f"{v} : son énoncé ou sa preuve renvoie à {x}, qui admet « {b.get('objet', '')[:50]} » ; "
                       f"déclarer l'admis transmis (entrée de lieu enonce ou preuve)")
                break

# ------------------------------------------------------------------ rangs et numéros
for gid, d in D.items():
    for v in nx.topological_sort(d):
        noeuds[v]['rang'] = max((noeuds[p]['rang'] + 1 for p in d.predecessors(v)), default=0)
    compteur = defaultdict(int)
    ordre = list(nx.lexicographical_topological_sort(
        d, key=lambda v: [n['id'] for n in G[gid]['noeuds']].index(v)))
    for v in ordre:
        nat = noeuds[v]['nature']
        if nat in NUMEROTEES:
            compteur[nat] += 1; noeuds[v]['numero'] = compteur[nat]

if erreurs:
    print("ERREURS :"); [print("  -", e) for e in erreurs]; sys.exit(1)

# ------------------------------------------------------------------ mise en page
ECART_Y, MARGE = 108, 36
SEP_NOEUDS, SEP_FICTIF = 30, 18
ATTRACTIONS = (0.0, 0.3, 1.0)   # poids de l'attraction vers le milieu essayés par disposer (0 : placement d'origine)
RESSERRER_ECHANGES = 2          # passes d'échanges de voisins qui rétrécissent un graphe sans le grandir ailleurs
LARGEUR_CIBLE = 1000            # au-delà, disposer replie sur deux lignes des étiquettes du rang le plus large
HAUTEUR_REF = {}                # hauteur de la disposition de référence de chaque graphe, sans repli (disposer)

def taille(n, entree=False, replie=False):
    if n['famille'] in NOMBRES and not entree: return 48, 48
    suffixe = (' ⋆' if n.get('choix') else '') + (' †' if n.get('_signe') else '')
    lab = n['etiquette'] + suffixe
    larg = len(lab) * 7.1 + 30
    mots = n['etiquette'].split(' ')
    if larg <= 176 and not (replie and len(mots) > 1): return max(larg, 92), 44
    # Étiquette sur deux lignes (3 nov. 2026) : la bulle prend la largeur de la plus longue des deux lignes de
    # la coupure la plus équilibrée (aux espaces), plus 6 px de jeu, au lieu de 176 px d'office. Le navigateur
    # remplit les lignes au plus long : à cette largeur, il ne lui en faut pas plus de deux. Une étiquette qui
    # tiendrait sur une ligne n'est repliée ainsi (replie) que pour rétrécir un graphe trop large (disposer).
    if len(mots) < 2: return 176, 60
    ligne = min(max(len(' '.join(mots[:i])), len(' '.join(mots[i:]))) for i in range(1, len(mots)))
    return min(176, max(92, (ligne + len(suffixe)) * 7.1 + 36)), 60

def croisements_bande(ordre, t, voisins_haut):
    """Croisements entre les couches t et t + 1 pour l'ordre donné (dictionnaire couche → liste)."""
    bas = {v: i for i, v in enumerate(ordre[t])}
    haut = {v: i for i, v in enumerate(ordre[t + 1])}
    # paires de segments de sens opposé = inversions des arrivées, les départs étant triés
    segs = sorted((bas[u], haut[v]) for u in ordre[t] for v in voisins_haut[u])
    vus, n_ = [], 0
    for _, h in segs:
        k_ = bisect_right(vus, h); n_ += len(vus) - k_; vus.insert(k_, h)
    return n_

def croisements_autour(ordre, t, voisins_haut, nmax):
    """Croisements des deux bandes qui touchent la couche t : ceux que change un échange dans cette couche."""
    return ((croisements_bande(ordre, t - 1, voisins_haut) if t > 0 else 0)
            + (croisements_bande(ordre, t, voisins_haut) if t < nmax else 0))

ESSAIS = {}   # ordres calculés par disposer, par graphe et rangement (ils ne dépendent pas des largeurs)

def replier(gid, lay):
    """Bulles d'une ligne à replier sur deux lignes pour rétrécir un graphe trop large (3 nov. 2026). Tant que le
    rang le plus large de la disposition lay, bulles serrées, ne laisse pas espérer une largeur LARGEUR_CIBLE, on
    replie celle de ses étiquettes d'au moins deux mots dont le repli fait gagner le plus ; on s'arrête quand ce
    rang n'en a plus."""
    racine = gid == racines[0]['graphe']
    w, rangs, ids = {}, defaultdict(list), {}
    for p in lay['noeuds']:
        v = ('↑' if p['entree'] else '') + p['id']
        w[v] = p['w']; rangs[p['y']].append(v); ids[v] = p
    plis = set()
    def plein_(c): return sum(w[v] for v in c) + SEP_NOEUDS * (len(c) - 1) + 2 * MARGE + (64 if racine else 0)
    # le jeu entre la largeur du graphe et celle de son rang le plus large serré est supposé constant
    cible = LARGEUR_CIBLE - (lay['largeur'] - max(plein_(c) for c in rangs.values()))
    while True:
        c = max(rangs.values(), key=plein_)
        if plein_(c) <= cible: break
        gains = []
        for v in c:
            n = noeuds[ids[v]['id']]
            if v in plis or ids[v]['h'] != 44: continue
            w2 = taille(n, entree=ids[v]['entree'], replie=True)[0]
            if w2 < w[v] - 1: gains.append((w[v] - w2, v, w2))
        if not gains: break
        gain, v, w2 = max(gains, key=lambda g_: (g_[0], g_[1]))
        plis.add(v); w[v] = w2
    return frozenset(plis)

def disposer(gid, impose=None, replies=None):
    # Graphe trop large (3 nov. 2026) : on essaie de replier sur deux lignes des étiquettes de son rang le plus
    # large ; la disposition repliée n'est gardée que si elle est plus étroite, pas plus haute, ne croise pas
    # plus et passe les vérifications.
    if impose is None and replies is None:
        lay = disposer(gid, replies=frozenset())
        plis = replier(gid, lay) if lay['largeur'] > LARGEUR_CIBLE else frozenset()
        if not plis: return lay
        n_err, haut_ref = len(erreurs), HAUTEUR_REF[gid]
        lay2 = disposer(gid, replies=plis)
        if (len(erreurs) == n_err and lay2['largeur'] < lay['largeur'] and lay2['hauteur'] <= haut_ref
                and lay2['croisements'] <= lay['croisements']):
            return lay2
        del erreurs[n_err:]
        return lay
    replies = replies or frozenset()
    g = G[gid]
    # Graphe reconstruit dans l'ordre des fichiers de contenu : sans cela, l'ordre de parcours
    # des ensembles, propre à chaque exécution de Python, changeait la disposition d'une fois à l'autre.
    rang_yaml = {n['id']: k for k, n in enumerate(g['noeuds'])}
    r = nx.DiGraph()
    r.add_nodes_from(sorted(R[gid].nodes, key=rang_yaml.get))
    r.add_edges_from(sorted(R[gid].edges, key=lambda e: (rang_yaml[e[0]], rang_yaml[e[1]])))
    entrees = list(g['entrees'])
    for e, cibles in g['entrees'].items():
        r.add_node('↑' + e)
        for c in cibles: r.add_edge('↑' + e, c)
    # rangs : plus long chemin depuis les sources
    # dans le graphe racine, il n'y a pas d'entrées ; ailleurs, elles occupent seules le rang 0
    plancher = 1 if entrees else 0
    rang = {}
    for v in nx.topological_sort(r):
        base = 0 if v.startswith('↑') else plancher
        rang[v] = max([base] + [rang[p] + 1 for p in r.predecessors(v)])
    def essai(rang):
        rang = dict(rang)
        # nœuds fictifs sur les arêtes longues
        chaines, couches = [], defaultdict(list)
        for v in r.nodes: couches[rang[v]].append(v)
        k = 0
        for a, b in r.edges():
            ch = [a]
            for t in range(rang[a] + 1, rang[b]):
                f = f'·{k}'; k += 1; rang[f] = t; couches[t].append(f); ch.append(f)
            ch.append(b); chaines.append(ch)
        nmax = max(rang.values())
        voisins_bas, voisins_haut = defaultdict(list), defaultdict(list)
        for ch in chaines:
            for u, v in zip(ch, ch[1:]): voisins_haut[u].append(v); voisins_bas[v].append(u)

        # Ordre des nœuds dans chaque rang : on minimise les croisements d'arêtes.
        # Heuristique de Sugiyama : balayages par barycentres, puis échanges de voisins (transposition),
        # le tout à partir de plusieurs ordres de départ déterministes ; on garde le meilleur.
        def croisements(ordre):
            return sum(croisements_bande(ordre, t, voisins_haut) for t in range(nmax))
        def transposer(ordre):
            for _ in range(30):
                ameliore = False
                for t in range(nmax + 1):
                    c = ordre[t]
                    # Un échange de deux voisins ne change que les croisements entre leurs propres arêtes :
                    # on compare ceux-ci avant et après (même décision que le recomptage des deux bandes).
                    ih = {w: j for j, w in enumerate(ordre[t + 1])} if t < nmax else {}
                    ib = {w: j for j, w in enumerate(ordre[t - 1])} if t > 0 else {}
                    for i in range(len(c) - 1):
                        u, v = c[i], c[i + 1]
                        avant = apres = 0
                        for vois, idx in ((voisins_haut, ih), (voisins_bas, ib)):
                            for a in vois[u]:
                                for b in vois[v]:
                                    if idx[a] > idx[b]: avant += 1
                                    elif idx[a] < idx[b]: apres += 1
                        if apres < avant: c[i], c[i + 1] = v, u; ameliore = True
                if not ameliore: return
        def balayer(ordre):
            meilleur, score = {t: list(c) for t, c in ordre.items()}, croisements(ordre)
            for it in range(24):
                montee = it % 2 == 0
                rng = range(1, nmax + 1) if montee else range(nmax - 1, -1, -1)
                for t in rng:
                    ref = {v: i for i, v in enumerate(ordre[t - 1 if montee else t + 1])}
                    def bary(v, i):
                        vs = [ref[w] for w in (voisins_bas[v] if montee else voisins_haut[v]) if w in ref]
                        return (sum(vs) / len(vs), i) if vs else (i, i)
                    ordre[t] = [v for i, v in sorted(enumerate(ordre[t]), key=lambda iv: bary(iv[1], iv[0]))]
                transposer(ordre)
                s = croisements(ordre)
                if s < score: meilleur, score = {t: list(c) for t, c in ordre.items()}, s
                if score == 0: break
            return meilleur, score
        departs = [{t: list(couches[t]) for t in range(nmax + 1)},
                   {t: list(reversed(couches[t])) for t in range(nmax + 1)}]
        # Six ordres aléatoires suffisent : une résolution exacte par programmation en nombres entiers
        # (29 oct. 2026, CP-SAT, rangement fixé) donne le même minimum pour chaque graphe intérieur, et
        # 15 pour l'édifice, contre 16 ici, que 300 départs n'améliorent pas.
        for graine in range(6):
            hasard = random.Random(graine)
            departs.append({t: hasard.sample(couches[t], len(couches[t])) for t in range(nmax + 1)})
        ordre, score, obtenus = None, None, []
        for d in departs:
            o, s = balayer(d)
            if score is None or s < score: ordre, score = o, s
            obtenus.append((s, o))
        # Variantes (3 nov. 2026) : tous les ordres distincts de moindre nombre de croisements trouvés par les
        # départs, et leurs miroirs (chaque couche lue de droite à gauche : mêmes croisements). Le premier est
        # l'ordre retenu jusqu'ici ; les autres ne servent qu'à départager par la largeur (plus bas).
        variantes, vus = [], set()
        for o in [ordre] + [o for s, o in obtenus if s == score]:
            for o2 in (o, {t: list(reversed(c)) for t, c in o.items()}):
                cle = tuple(tuple(o2[t]) for t in range(nmax + 1))
                if cle not in vus: vus.add(cle); variantes.append(o2)

        return rang, couches, chaines, nmax, voisins_bas, voisins_haut, ordre, score, variantes

    # Autres rangements possibles (29 oct. 2026) : au plus tard, et un rangement qui raccourcit les
    # arêtes (chaque nœud libre va à la médiane des rangs que lui imposent ses voisins). On garde celui
    # qui donne le moins de croisements ; à égalité, celui dont les arêtes sont les plus courtes, puis le
    # rangement au plus tôt d'origine.
    def fixe(v): return v.startswith('↑')
    def bornes(rg, v):
        lo = max([0 if fixe(v) else plancher] + [rg[p] + 1 for p in r.predecessors(v)])
        hi = min([rg[s_] - 1 for s_ in r.successors(v)] or [max(rg.values())])
        return lo, hi
    candidats = [rang]
    tard = dict(rang)
    for v in reversed(list(nx.topological_sort(r))):
        if fixe(v): continue
        lo, hi = bornes(tard, v)
        if list(r.successors(v)): tard[v] = hi
    candidats.append(tard)
    court = dict(rang)
    for _ in range(20):
        bouge = False
        for v in nx.topological_sort(r):
            if fixe(v): continue
            lo, hi = bornes(court, v)
            cibles = sorted([court[p] + 1 for p in r.predecessors(v)] + [court[s_] - 1 for s_ in r.successors(v)])
            if not cibles or lo > hi: continue
            m = min(max(cibles[(len(cibles) - 1) // 2], lo), hi)
            if m != court[v]: court[v] = m; bouge = True
        if not bouge: break
    candidats.append(court)
    # Rangs resserrés (3 nov. 2026) : quand le rang le plus large borne la largeur, on déplace l'un de ses nœuds
    # vers un autre rang que ses dépendances permettent (entre ses prédécesseurs et ses successeurs, sans créer de
    # rang nouveau), celui qui fait le plus baisser la largeur du plus large rang, et l'on recommence. Les rangements
    # obtenus ne sont que des candidats de plus : ils ne sont retenus (plus bas) que s'ils ne croisent pas plus,
    # sont plus étroits, et pas plus hauts.
    def plein(rg):
        lg = defaultdict(float)
        for v, t in rg.items():
            lg[t] += (taille(noeuds[v[1:]], entree=True, replie=v in replies)[0] if fixe(v)
                      else taille(noeuds[v], replie=v in replies)[0]) + SEP_NOEUDS
        return lg
    def resserrer(rg):
        rg = dict(rg)
        for _ in range(len(rg)):
            lg = plein(rg)
            pire = max(lg.values())
            meilleur = None
            for t in sorted(lg, key=lambda t: -lg[t]):
                if lg[t] < pire: break
                for v in r.nodes:
                    if rg[v] != t or fixe(v): continue
                    lo, hi = bornes(rg, v)
                    w = plein({v: 0})[0]
                    for t2 in range(lo, hi + 1):
                        if t2 == t: continue
                        nouveau = max([lg[t2] + w, lg[t] - w] + [lg[u] for u in lg if u not in (t, t2)])
                        c_ = (nouveau, abs(t2 - t), rang_yaml[v], t2)
                        if nouveau < pire and (meilleur is None or c_ < meilleur[0]): meilleur = (c_, v, t2)
            if meilleur is None: break
            rg[meilleur[1]] = meilleur[2]
        return rg
    anciens = len(candidats)
    for rg in (list(candidats) if impose is None and gid != racines[0]['graphe'] else []):
        rs = resserrer(rg)
        if all(rs != c_ for c_ in candidats): candidats.append(rs)
    # Dans le graphe de l'édifice, le rang affiché est la longueur du plus long chemin depuis la logique
    # (texte d'accueil) : seul le rangement au plus tôt le respecte.
    if gid == racines[0]['graphe']: candidats, anciens = [rang], 1
    def longueur(rg): return sum(rg[b] - rg[a] - 1 for a, b in r.edges())
    def placer(e_, mu=0.0):
        """Abscisses des nœuds pour l'ordre e_[6]. mu > 0 ajoute à chaque nœud une attraction vers le milieu
        du graphe (poids mu, à côté des poids 1 et 3 des voisins) : le graphe se resserre au lieu de dériver
        en escalier ; l'ordre, donc le nombre de croisements, ne change pas."""
        rang, couches, chaines, nmax, voisins_bas, voisins_haut, ordre, score = e_[:8]
        dims = {}
        for v in rang:
            if v.startswith('·'): dims[v] = (0, 0)
            elif v.startswith('↑'): dims[v] = taille(noeuds[v[1:]], entree=True, replie=v in replies)
            else: dims[v] = taille(noeuds[v], replie=v in replies)
        def sep(a, b):
            fict = a.startswith('·') or b.startswith('·')
            return (dims[a][0] + dims[b][0]) / 2 + (SEP_FICTIF if fict else SEP_NOEUDS)
        x = {}
        for t, c in ordre.items():
            cur = 0
            for i, v in enumerate(c):
                if i: cur += sep(c[i - 1], v)
                x[v] = cur
        # voisins, poids et écarts ne dépendent que de l'ordre : calculés une fois pour les 60 balayages
        attire = {}
        for v in rang:
            vs = voisins_bas[v] + voisins_haut[v]
            poids = [3 if (w.startswith('·') or v.startswith('·')) else 1 for w in vs]
            # Une feuille posée au-dessus (nœud sans successeur) suit son parent sans l'attirer :
            # sinon chaque embranchement décale la chaîne principale, et les décalages s'accumulent.
            poids = [p * (0.2 if (w in voisins_haut[v] and not voisins_haut[w] and len(vs) > 1) else 1)
                     for w, p in zip(vs, poids)]
            attire[v] = (list(zip(vs, poids)), sum(poids))
        ecarts = {t: [sep(c[i - 1], c[i]) for i in range(1, len(c))] for t, c in ordre.items()}
        # Les balayages alternent de sens. Dès que l'état après un balayage est exactement celui d'il y a deux
        # balayages, la suite est périodique : on s'arrête, avec l'état qu'aurait donné le 60e (même résultat).
        precedents = []
        for it in range(60):
            if len(precedents) == 2 and x == precedents[0]:
                if (60 - it) % 2: x = precedents[1]
                break
            precedents = (precedents + [dict(x)])[-2:]
            rng = range(nmax + 1) if it % 2 == 0 else range(nmax, -1, -1)
            if mu: centre = (min(x.values()) + max(x.values())) / 2
            for t in rng:
                c, ec = ordre[t], ecarts[t]
                voulu = []
                for v in c:
                    vp, sp = attire[v]
                    if mu: voulu.append((sum(x[w] * p for w, p in vp) + mu * centre) / (sp + mu))
                    else: voulu.append(sum(x[w] * p for w, p in vp) / sp if vp else x[v])
                # placement au plus près des positions voulues, ordre et écarts respectés
                g_ = list(voulu)
                for i in range(1, len(c)): g_[i] = max(g_[i], g_[i - 1] + ec[i - 1])
                d_ = list(voulu)
                for i in range(len(c) - 2, -1, -1): d_[i] = min(d_[i], d_[i + 1] - ec[i])
                moy = [(a + b) / 2 for a, b in zip(g_, d_)]
                for i in range(1, len(c)): moy[i] = max(moy[i], moy[i - 1] + ec[i - 1])
                for i, v in enumerate(c): x[v] = moy[i]
        # Redressement : une couche réduite à un seul nœud, de parent unique, est alignée sur ce parent,
        # et tout ce qui est au-dessus suit. Toute arête qui traverse la couche passe par ce nœud
        # (les arêtes longues y auraient un nœud fictif), donc aucune autre arête n'est déformée.
        for t in range(1, nmax + 1):
            c = ordre[t]
            if len(c) == 1 and len(voisins_bas[c[0]]) == 1:
                d = x[voisins_bas[c[0]][0]] - x[c[0]]
                for v in x:
                    if rang[v] >= t: x[v] += d
        # Centrage de l'édifice (demande de l'auteur, 28 oct. 2026) : chaque couche est translatée pour que
        # le milieu de ses bulles soit à l'aplomb de la source (la logique). Une translation d'une couche
        # entière, nœuds fictifs compris, garde l'ordre dans chaque couche, donc le nombre de croisements ;
        # la vérification « aucune arête ne traverse un nœud », plus bas, porte sur le tracé obtenu.
        if gid == racines[0]['graphe']:
            sources = [v for v in ordre[0] if not v.startswith('·')]
            axe = (min(x[v] - dims[v][0] / 2 for v in sources) + max(x[v] + dims[v][0] / 2 for v in sources)) / 2
            for t in range(1, nmax + 1):
                vrais = [v for v in ordre[t] if not v.startswith('·')]
                if not vrais: continue
                milieu = (min(x[v] - dims[v][0] / 2 for v in vrais) + max(x[v] + dims[v][0] / 2 for v in vrais)) / 2
                for v in ordre[t]: x[v] += axe - milieu
        # Routage des arêtes en pistes (28 oct. 2026, demande de l'auteur : pouvoir suivre chaque flèche).
        # 1. Redressement des arêtes longues : leurs nœuds fictifs sont alignés à la verticale aussi longtemps
        #    que les voisins de couche le permettent (ordre et écarts gardés, donc croisements inchangés).
        # 2. Ports : chaque arête part d'un point distinct du haut de sa bulle et arrive en un point distinct
        #    du bas de sa cible, rangés de gauche à droite comme leurs destinations.
        # 3. Pistes : entre deux couches, chaque changement d'abscisse se fait sur une horizontale qui lui
        #    est propre (coins arrondis) ; deux horizontales qui se recouvrent sont sur deux pistes
        #    différentes, ordonnées pour ne pas se croiser sans nécessité ; la bande s'élargit au besoin.
        #    Deux arêtes ne se superposent donc jamais : elles ne peuvent que se croiser à angle droit.
        pos = {v: i for t_ in range(nmax + 1) for i, v in enumerate(ordre[t_])}
        def intervalle(f):
            c = ordre[rang[f]]; i = pos[f]
            lo = x[c[i - 1]] + sep(c[i - 1], f) if i > 0 else -1e9
            hi = x[c[i + 1]] - sep(f, c[i + 1]) if i < len(c) - 1 else 1e9
            return lo, hi
        for _ in range(4):
            for ch in sorted(chaines, key=lambda ch: -len(ch)):
                fs = ch[1:-1]
                if not fs: continue
                a_, b_ = ch[0], ch[-1]
                i, prec = 0, x[a_]
                while i < len(fs):
                    lo, hi = intervalle(fs[i]); j = i + 1
                    while j < len(fs):
                        l2, h2 = intervalle(fs[j])
                        if max(lo, l2) <= min(hi, h2): lo, hi = max(lo, l2), min(hi, h2); j += 1
                        else: break
                    if i == 0 and lo <= x[a_] <= hi: val = x[a_]
                    elif j == len(fs) and lo <= x[b_] <= hi: val = x[b_]
                    else: val = min(max(prec, lo), hi)
                    for k in range(i, j): x[fs[k]] = val
                    prec, i = val, j
        return rang, couches, chaines, nmax, voisins_bas, voisins_haut, ordre, score, dims, sep, x, pos, intervalle
    # Parmi les rangements de moindre nombre de croisements, on garde celui dont la disposition finale est
    # la moins large, puis celui dont les arêtes sont les plus courtes (moins de nœuds fictifs), puis le
    # rangement au plus tôt (30 oct. 2026 : une source isolée descendait au rang le plus bas et étirait le
    # graphe ar-topo sur 1745 px).
    # Resserrement (3 nov. 2026) : pour chaque rangement, on essaie aussi les autres ordres de moindre nombre de
    # croisements (variantes d'essai) et des placements attirés vers le milieu (ATTRACTIONS). La disposition
    # que donnait la règle précédente (premier ordre, sans attraction) sert de référence ; on retient la plus
    # étroite des autres si elle n'est pas plus haute que la référence et que son tracé passe les vérifications
    # (pointes, aucune bulle traversée, pas plus de faux départs). Largeur, hauteur et croisements ne peuvent donc
    # qu'être conservés ou diminuer par rapport à cette référence. Par rapport à la mise en page antérieure au
    # 3 nov. 2026 (bulles de deux lignes de 176 px, que `taille` a resserrées), l'absence de régression n'est pas
    # garantie : elle a été constatée en mesurant tous les graphes avant et après.
    # Le tracé d'une candidate est obtenu en rappelant disposer avec la disposition imposée.
    if impose is not None:
        place, verifier = impose
    else:
        def essai_memo(rg):
            cle = (gid, tuple(sorted(rg.items())))
            if cle not in ESSAIS: ESSAIS[cle] = essai(rg)
            return ESSAIS[cle]
        essais = [(essai_memo(rg), longueur(rg), k_) for k_, rg in enumerate(candidats)]
        mini = min(e_[7] for e_, _, k_ in essais if k_ < anciens)
        def etendue(pl):
            xs, ds = pl[10], pl[8]
            return round(max(xs[v] + ds[v][0] / 2 for v in xs) - min(xs[v] - ds[v][0] / 2 for v in xs))
        options = []
        for e_, lg, k_ in essais:
            if e_[7] > mini or (k_ < anciens and e_[7] != mini): continue
            for j, o in enumerate(e_[8]):
                for a_, mu in enumerate(ATTRACTIONS):
                    pl = placer(e_[:6] + (o, e_[7]), mu)
                    options.append(((etendue(pl), lg, k_, j, a_), pl, e_, mu))
        cle_ref, place, e_ref, _ = min((o_ for o_ in options if o_[0][2] < anciens and o_[0][3] == 0 and o_[0][4] == 0),
                                       key=lambda o_: o_[0])
        lay_ref, _, faux_ref = disposer(gid, (place, False))
        haut_ref = lay_ref['hauteur']
        if not replies: HAUTEUR_REF[gid] = haut_ref
        # Avec des étiquettes repliées, la borne est la disposition sans repli (sa hauteur ici, sa largeur dans
        # l'appel extérieur) : on prend la plus étroite des candidates qui n'est pas plus haute qu'elle, même si
        # elle est un peu plus large que la référence repliée.
        borne = cle_ref[0]
        if replies: haut_ref, borne = HAUTEUR_REF[gid], float('inf')
        def admissible(pl):
            lay_, err_, faux_ = disposer(gid, (pl, False))
            if err_ or lay_['hauteur'] > haut_ref or faux_ > faux_ref: return None
            lay_, err_, _ = disposer(gid, (pl, True))
            return None if err_ else lay_
        choisi = (cle_ref[0], place, e_ref, 0.0, None)
        for c_, pl, e_, mu in sorted(options, key=lambda o_: o_[0]):
            if c_[0] >= borne: break
            lay_ = admissible(pl)
            if lay_: choisi = (c_[0], pl, e_, mu, lay_); break
        if choisi[4] is None:
            # Aucune candidate plus étroite : parmi celles de même largeur que la référence, on ne tente que la
            # moins haute (une seule vérification complète) ; elle n'est gardée que si elle est strictement moins
            # haute que la référence.
            egales = [(disposer(gid, (o_[1], False))[0]['hauteur'], o_[0], o_) for o_ in options
                      if o_[0][0] == cle_ref[0] and o_[0] != cle_ref]
            if egales:
                h_, _, (c_, pl, e_, mu) = min(egales, key=lambda h: (h[0], h[1]))
                lay_ = admissible(pl) if h_ < haut_ref else None
                if lay_: choisi = (c_[0], pl, e_, mu, lay_)
        if RESSERRER_ECHANGES:
            # Échanges de voisins dans une couche qui ne font pas croiser plus et rétrécissent encore. Le nombre
            # de croisements est tenu à jour (un échange peut aussi le faire baisser).
            larg_, pl, e_, mu, lay_ = choisi
            vh, nm = e_[5], e_[3]
            score_ = pl[7]
            o = {t: list(c) for t, c in pl[6].items()}
            for _ in range(RESSERRER_ECHANGES):
                ameliore = False
                for t in range(nm + 1):
                    c = o[t]
                    for i in range(len(c) - 1):
                        avant_ = croisements_autour(o, t, vh, nm)
                        c[i], c[i + 1] = c[i + 1], c[i]
                        apres_ = croisements_autour(o, t, vh, nm)
                        if apres_ <= avant_:
                            pl2 = placer(e_[:6] + ({t_: list(c_) for t_, c_ in o.items()}, score_ - avant_ + apres_), mu)
                            w2 = etendue(pl2)
                            if w2 < larg_:
                                l2 = admissible(pl2)
                                if l2:
                                    larg_, pl, lay_, ameliore = w2, pl2, l2, True
                                    score_ += apres_ - avant_; continue
                        c[i], c[i + 1] = c[i + 1], c[i]
                if not ameliore: break
            choisi = (larg_, pl, e_, mu, lay_)
        if choisi[4]: return choisi[4]
        verifier = True
    signales = [] if impose is not None else erreurs
    signaler = signales.append
    rang, couches, chaines, nmax, voisins_bas, voisins_haut, ordre, score, dims, sep, x, pos, intervalle = place
    x = dict(x)
    xmin = min(x[v] - dims[v][0] / 2 for v in x)
    xmax = max(x[v] + dims[v][0] / 2 for v in x)
    decal = MARGE - xmin
    if gid == racines[0]['graphe']: decal += 64   # place des étiquettes de rang
    for v in x: x[v] += decal
    largeur = xmax - xmin + 2 * MARGE + (64 if gid == racines[0]['graphe'] else 0)
    HMAX = max(h for w, h in dims.values())
    rond = lambda v: not v.startswith('·') and not v.startswith('↑') and noeuds[v]['famille'] in NOMBRES

    # ports
    sorties, arrivees = defaultdict(list), defaultdict(list)
    for k, ch in enumerate(chaines):
        sorties[ch[0]].append(k); arrivees[ch[-1]].append(k)
    port_dep, port_arr = {}, {}
    def repartir(v, ks, cle):
        ks = sorted(ks, key=cle)
        w = dims[v][0]
        utile = max(0.0, w / 2 - (14 if rond(v) else 22))
        ecart = min(14.0, 2 * utile / (len(ks) - 1)) if len(ks) > 1 else 0
        return {k: x[v] + (i - (len(ks) - 1) / 2) * ecart for i, k in enumerate(ks)}
    def caler(v, ports, voisin):
        """Glisse en bloc les ports de v (sans changer leur écart ni sortir de la bulle) pour aligner
        exactement sur la verticale voisine les flèches qui feraient sinon un crochet de quelques pixels."""
        if not ports: return ports
        utile = max(0.0, dims[v][0] / 2 - (14 if rond(v) else 22))
        lo = x[v] - utile - min(ports.values()); hi = x[v] + utile - max(ports.values())
        def crochets(dl):
            return sum(1 for k, px in ports.items() if 0.5 < abs(voisin(k) - (px + dl)) < 16)
        cands = [0.0] + [voisin(k) - px for k, px in ports.items() if lo - 1e-9 <= voisin(k) - px <= hi + 1e-9]
        meilleur = min(cands, key=lambda dl: (crochets(dl), abs(dl)))
        return {k: px + meilleur for k, px in ports.items()}
    for v, ks in sorties.items():
        pd = repartir(v, ks, lambda k: (x[chaines[k][1]], x[chaines[k][-1]]))
        port_dep.update(caler(v, pd, lambda k: x[chaines[k][1]]))
    for v, ks in arrivees.items():
        pa = repartir(v, ks, lambda k: (x[chaines[k][-2]], x[chaines[k][0]]))
        port_arr.update(caler(v, pa, lambda k: x[chaines[k][-2]] if len(chaines[k]) > 2 else port_dep[k]))
    def abscisse(k, i):
        ch = chaines[k]
        if i == 0: return port_dep[k]
        if i == len(ch) - 1: return port_arr[k]
        return x[ch[i]]

    # pistes, couche par couche
    PISTE = 8
    piste, npistes = {}, {}
    for t in range(nmax):
        segs = []
        for k, ch in enumerate(chaines):
            for i in range(len(ch) - 1):
                if rang[ch[i]] == t:
                    x0, x1 = abscisse(k, i), abscisse(k, i + 1)
                    if abs(x1 - x0) >= 0.5: segs.append((k, i, x0, x1))
        def recouvre(s, u):
            m = 10
            return min(s[2], s[3]) - m < max(u[2], u[3]) and min(u[2], u[3]) - m < max(s[2], s[3])
        # « s au-dessus de u » quand l'ordre est conservé : vers la droite, celui de gauche ; vers la
        # gauche, celui de droite (sinon l'horizontale de l'un couperait la verticale de l'autre).
        def dessus(s, u):
            if not recouvre(s, u): return False
            ds, du = s[3] > s[2], u[3] > u[2]
            if ds != du: return False
            inverse = (s[2] - u[2]) * (s[3] - u[3]) < 0
            if inverse: return False
            return s[2] < u[2] if ds else s[2] > u[2]
        # ordre de traitement compatible : vers la droite par abscisse de départ croissante, vers la gauche
        # décroissante ; on alterne les deux familles, qui ne se contraignent pas entre elles.
        segs.sort(key=lambda s: (0, s[2]) if s[3] > s[2] else (1, -s[2]))
        # Relais (3 nov. 2026) : si une arête u finit son horizontale à l'abscisse exacte où une autre s part de sa
        # bulle, la montée de u (de sa piste au haut de la bande) et celle de s (du bas de la bande à sa piste) sont
        # sur la même verticale ; elles se superposeraient si la piste de u était sous celle de s. u doit donc être
        # au-dessus de s. (Dans une disposition où l'ordre des pistes convient déjà, rien ne change.)
        def relais(u, s): return abs(u[3] - s[2]) < 0.5 and u[0] != s[0]
        # Quand l'arête du dessus n'est traitée qu'après l'autre (sens opposés), on recommence en la traitant
        # d'abord ; une bande sans relais garde exactement l'attribution d'origine.
        for _ in range(3):
            attribue = {}
            for s in segs:
                mini = max([attribue[u] + 1 for u in attribue if dessus(u, s) or relais(u, s)], default=0)
                pris = {attribue[u] for u in attribue if recouvre(u, s)}
                p_ = mini
                while p_ in pris: p_ += 1
                attribue[s] = p_
            fautifs = [u for u in segs for s in segs if relais(u, s) and attribue[u] >= attribue[s]]
            if not fautifs: break
            segs = [u for u in segs if u in fautifs] + [u for u in segs if u not in fautifs]
        for s, p_ in attribue.items(): piste[(s[0], s[1])] = p_
        npistes[t] = max(attribue.values(), default=-1) + 1
    # Faux départs (3 nov. 2026, relecture : dans zf, la flèche Langage → Axiome du choix montait le long de
    # Fondation puis passait à l'horizontale juste au-dessus d'elle, et se lisait « Fondation → Axiome du
    # choix »). Une arête longue qui traverse le rang t par un nœud fictif, puis change d'abscisse dans la bande
    # au-dessus de ce rang, semble partir de la bulle qu'elle longeait si son horizontale part vers cette bulle et la
    # surplombe : la verticale passe à quelques pixels de son bord, puis la flèche tourne au-dessus d'elle comme si
    # elle en sortait. On compte ces cas (la bulle voisine du nœud fictif, du côté où tourne la flèche, n'étant ni
    # sa source ni sa cible) ; une disposition candidate n'est retenue que si elle n'en a pas plus que la
    # référence (plus bas, `admissible`). Une horizontale qui surplombe une bulle éloignée de sa verticale ne
    # trompe pas de la même façon : elle n'est pas comptée.
    faux_departs = 0
    for k, ch in enumerate(chaines):
        for i in range(1, len(ch) - 1):
            if (k, i) not in piste: continue
            x0, x1 = abscisse(k, i), abscisse(k, i + 1)
            c = ordre[rang[ch[i]]]; j = pos[ch[i]] + (1 if x1 > x0 else -1)
            if not 0 <= j < len(c): continue
            v = c[j]
            if v.startswith('·') or v in (ch[0], ch[-1]): continue
            if min(x0, x1) < x[v] + dims[v][0] / 2 and max(x0, x1) > x[v] - dims[v][0] / 2: faux_departs += 1
    # ordonnées des couches : la bande entre t et t + 1 contient ses pistes
    # DEGAGE : marge sous la couche supérieure, avant la première piste, pour que le dernier segment
    # vertical d'une flèche soit plus long que sa pointe (6 px) et monte toujours vers la bulle.
    DEGAGE = 10
    bande = {t: max(ECART_Y - HMAX, (npistes[t] + 1) * PISTE + DEGAGE) for t in range(nmax)}
    ycouche = {nmax: MARGE + 10}
    for t in range(nmax - 1, -1, -1): ycouche[t] = ycouche[t + 1] + HMAX + bande[t]
    y = {v: ycouche[rang[v]] for v in rang}
    hauteur = ycouche[0] + MARGE + 10

    places = []
    for v in rang:
        if v.startswith('·'): continue
        w, h = dims[v]
        places.append({'id': v[1:] if v.startswith('↑') else v, 'entree': v.startswith('↑'),
                       'x': round(x[v], 1), 'y': round(y[v], 1), 'w': round(w, 1), 'h': h})
    def bord(v, px, haut):
        """Ordonnée du bord haut (ou bas) de la bulle v à l'abscisse px."""
        h = dims[v][1]
        if rond(v):
            r_ = h / 2; d_ = min(abs(px - x[v]), r_ - 1)
            e_ = (r_ * r_ - d_ * d_) ** 0.5
        else: e_ = h / 2
        return y[v] - e_ if haut else y[v] + e_
    aretes, morceaux = [], []
    for k, ch in enumerate(chaines):
        a, b = ch[0], ch[-1]
        cx, cy = port_dep[k], bord(a, port_dep[k], True) - (7 if a.startswith('↑') else 0)   # au-dessus de « niveau supérieur »
        d = f'M{cx:.1f},{cy:.1f}'; poly = [(cx, cy)]
        dernier_y = cy                     # ordonnée d'où part le dernier segment vertical
        for i in range(len(ch) - 1):
            t = rang[ch[i]]
            x0, x1 = abscisse(k, i), abscisse(k, i + 1)
            if (k, i) in piste:
                haut_bande = ycouche[t + 1] + HMAX / 2 + DEGAGE
                pas = (bande[t] - DEGAGE) / (npistes[t] + 1)
                yk = haut_bande + (piste[(k, i)] + 1) * pas
                s_ = 1 if x1 > x0 else -1
                rc = min(8.0, abs(x1 - x0) / 2, pas * 0.9)
                d += f' L{x0:.1f},{yk + rc:.1f} Q{x0:.1f},{yk:.1f} {x0 + s_ * rc:.1f},{yk:.1f}'
                d += f' L{x1 - s_ * rc:.1f},{yk:.1f} Q{x1:.1f},{yk:.1f} {x1:.1f},{yk - rc:.1f}'
                poly += [(x0, yk), (x1, yk)]
                dernier_y = yk - rc
        fx = port_arr[k]; fy = bord(b, fx, False) + 6
        if dernier_y - fy < 3:
            signaler(f"[{gid}] la flèche {a}->{b} arrive par un segment trop court ({dernier_y - fy:.1f} px) : sa pointe serait mal orientée")
        d += f' L{fx:.1f},{fy:.1f}'; poly.append((fx, fy))
        for p0, p1 in zip(poly, poly[1:]): morceaux.append((a, b, 'L', p0, p1))
        aretes.append({'de': a[1:] if a.startswith('↑') else a, 'vers': b,
                       'entree': a.startswith('↑'), 'd': d})
    # Vérification des candidates (3 nov. 2026, relecture) : deux arêtes ne doivent jamais se superposer. Un port
    # de départ peut tomber à l'abscisse exacte de la verticale d'arrivée d'une autre arête dans la même bande ;
    # une telle disposition candidate est écartée (la référence garde le comportement antérieur).
    if impose is not None and verifier:
        par_ligne = defaultdict(list)
        for a, b, _, (x0, y0), (x1, y1) in morceaux:
            if abs(x0 - x1) < 1e-6 and abs(y0 - y1) > 1e-6: par_ligne[('v', round(x0))].append((a, b, x0, *sorted((y0, y1))))
            elif abs(y0 - y1) < 1e-6 and abs(x0 - x1) > 1e-6: par_ligne[('h', round(y0))].append((a, b, y0, *sorted((x0, x1))))
        for (sens_, c_), segs_ in list(par_ligne.items()):
            voisins_ = segs_ + par_ligne.get((sens_, c_ + 1), [])
            for i, s in enumerate(segs_):
                for u in voisins_[i + 1:]:
                    if (s[0], s[1]) != (u[0], u[1]) and abs(s[2] - u[2]) < 0.5 and min(s[4], u[4]) - max(s[3], u[3]) > 1:
                        signaler(f"[{gid}] les arêtes {s[0]}->{s[1]} et {u[0]}->{u[1]} se superposent")
        # Les tracés ne doivent pas se couper plus souvent que l'ordre ne le prévoit (croisements annoncés).
        hs = [(a, b, y0, *sorted((x0, x1))) for a, b, _, (x0, y0), (x1, y1) in morceaux
              if abs(y0 - y1) < 1e-6 and abs(x0 - x1) > 1e-6]
        vs_ = [(a, b, x0, *sorted((y0, y1))) for a, b, _, (x0, y0), (x1, y1) in morceaux
               if abs(x0 - x1) < 1e-6 and abs(y0 - y1) > 1e-6]
        coupes = sum(1 for h in hs for v in vs_ if (h[0], h[1]) != (v[0], v[1])
                     and h[3] + 0.5 < v[2] < h[4] - 0.5 and v[3] + 0.5 < h[2] < v[4] - 0.5)
        if coupes > score: signaler(f"[{gid}] {coupes} croisements tracés pour {score} annoncés")
    # vérification : aucun tracé ne traverse un nœud autre que ses extrémités
    for m in (morceaux if verifier else []):
        a, b, typ, pts_ = m[0], m[1], m[2], m[3:]
        for i in range(0, 61):
            t = i / 60
            if typ == 'L':
                (x0, y0), (x1, y1) = pts_
                px, py = x0 + t * (x1 - x0), y0 + t * (y1 - y0)
            else:
                (x0, y0), (c1x, c1y), (c2x, c2y), (x1, y1) = pts_
                u = 1 - t
                px = u**3 * x0 + 3 * u**2 * t * c1x + 3 * u * t**2 * c2x + t**3 * x1
                py = u**3 * y0 + 3 * u**2 * t * c1y + 3 * u * t**2 * c2y + t**3 * y1
            for v in rang:
                if v in (a, b) or v.startswith('·'): continue
                w, h = dims[v]
                if abs(px - x[v]) < w / 2 + 4 and abs(py - y[v]) < h / 2 + 4:
                    msg = f"[{gid}] l'arête {a}->{b} traverse {v}"
                    if msg not in signales: signaler(msg)
                    break
    rangs = []
    if gid == racines[0]['graphe']:
        rangs = [{'rang': t, 'y': ycouche[t]} for t in range(nmax + 1)]
    lay = {'largeur': round(largeur), 'hauteur': round(hauteur), 'noeuds': places,
           'aretes': aretes, 'rangs': rangs, 'croisements': score}
    return (lay, signales, faux_departs) if impose is not None else lay

sortie = {'racine': racines[0]['graphe'], 'graphes': {}, 'noeuds': {}, 'lexique': {}}
for g in graphes:
    lay = disposer(g['graphe'])
    sortie['graphes'][g['graphe']] = {'id': g['graphe'], 'titre': g['titre'],
        'conteneur': g['conteneur'], 'parent': g.get('parent'), **lay}
    print(f"[{g['graphe']}] {len(g['noeuds'])} nœuds, {lay['largeur']}×{lay['hauteur']} px, "
          f"{lay['croisements']} croisement(s)")
if erreurs:
    print("ERREURS :"); [print("  -", e) for e in erreurs]; sys.exit(1)

for gid, d in D.items():
    g = G[gid]
    for n in g['noeuds']:
        v = n['id']
        amont = [e for e, cs in g['entrees'].items() if v in cs]
        sortie['noeuds'][v] = {k: n.get(k) for k in
            ['id', 'graphe', 'etiquette', 'titre', 'nature', 'famille', 'numero', 'rang',
             'texte', 'enonce', 'preuve', 'choix', 'remarques', 'sous', 'documents']}
        # documents à télécharger (fiche) : le fichier doit exister dans documents/
        for doc in n.get('documents') or []:
            if not os.path.exists(doc.get('fichier', '')):
                erreur(f"[{gid}] {v} : document introuvable {doc.get('fichier')}")
        sortie['noeuds'][v].update(parents=list(d.predecessors(v)), enfants=list(d.successors(v)),
                                   amont=amont, admis=bool(n.get('_signe')))
for t, e in lex.items():
    sortie['lexique'][t] = {'id': t, 'terme': e['terme'], 'definition': e['definition'],
                            'emplois': sorted(emplois[t]), 'defini': e['defini_dans'],
                            'voir': e.get('voir', []), 'notation': e.get('notation'),
                            'exemples': e['exemples'],
                            # théorie de premier niveau : le gabarit charge les exemples de cette seule théorie
                            'theorie': theorie_de(e['defini_dans']) if e['exemples'] else None}
# Inventaire des admis et des fiches ⋆ (page « État de l'édifice ») : il reste dans la page même quand
# les textes des branches sont chargés à la demande. Trié par rang de la théorie racine, puis dans l'ordre
# des fichiers de contenu.
def theorie_racine(v):
    n = noeuds[v]
    while n['graphe'] != racines[0]['graphe']: n = noeuds[G[n['graphe']]['conteneur']]
    return n['id']
rang_fichier = {n['id']: k for k, n in enumerate(n_ for g in graphes for n_ in g['noeuds'])}
def situe(v):
    return {'id': v, 'theorie': theorie_racine(v)}
cle_inv = lambda e: (noeuds[e['theorie']]['rang'], rang_fichier[e['theorie']], rang_fichier[e['id']])
sortie['admis'] = {
    'entrees': sorted(({**situe(n['id']), 'lieu': a['lieu'], 'statut': a['statut'], 'objet': a['objet'],
                        'renvoi': a.get('renvoi'), 'signe': any(a is b for b in n['_signe']),
                        # démonstrations d'origine (aval, ailleurs) d'une citation retenue pour le signe †
                        'demo': sorted({b['renvoi'] for a_, os_ in n['_signe_brut'] if a_ is a for b in os_
                                        if b.get('statut') in ('aval', 'ailleurs') and b is not a})}
                       for n in noeuds.values() for a in n.get('admis') or []),
                      key=cle_inv),
    'choix': sorted((situe(n['id']) for n in noeuds.values() if n.get('choix')), key=cle_inv)}

# ------------------------------------------------------------------ rubriques (cours, exercices…)
# Fichiers rubriques/*.yaml : chaque rubrique est passée telle quelle à la page ; on vérifie
# seulement que les renvois vers l'atlas (nœuds, termes) et entre rubriques existent.
rubriques = {}
for f in sorted(glob.glob('rubriques/*.yaml')):
    rubriques[os.path.basename(f)[:-5]] = yaml.safe_load(open(f, encoding='utf-8')) or {}
def verifie_rubrique(nom, objet, ou):
    if isinstance(objet, dict):
        for cle, v in objet.items():
            if cle in ('theories', 'noeuds'):
                for t in v or []:
                    if t not in noeuds: erreur(f"rubriques/{nom} {ou} : nœud inconnu {t}")
            elif cle == 'notions':
                for t in v or []:
                    if t not in lex: erreur(f"rubriques/{nom} {ou} : terme inconnu {t}")
            else:
                verifie_rubrique(nom, v, f"{ou}/{objet.get('id', cle)}")
    elif isinstance(objet, list):
        for x in objet: verifie_rubrique(nom, x, ou)
    elif isinstance(objet, str):
        verifie_refs(objet, f"rubriques/{nom} {ou}")
# « À revoir avant » (rubriques/cours-prerequis.yaml, MEMO_atlas_apropos.md §61) : chapitres existants, et du niveau
# scolaire juste en dessous seulement (règle de l'auteur, 9 nov. 2026).
PRECEDENT = {'premiere': ['seconde'], 'terminale': ['premiere'], 'expertes': ['premiere'], 'approfondies': ['premiere'],
             'ma': ['terminale', 'expertes', 'approfondies'], 'mp': ['ma'], 'l3': ['ma', 'mp'], 'm1': ['ma', 'mp', 'l3'], 'autres': ['ma', 'mp', 'l3']}
if 'cours-prerequis' in rubriques:
    _niv = {c['id']: c.get('niveau') for c in (rubriques.get('cours', {}).get('cours') or [])}
    for _c, _l in (rubriques['cours-prerequis'].get('a_revoir') or {}).items():
        if _c not in _niv: erreur(f"rubriques/cours-prerequis : chapitre inconnu {_c}"); continue
        for _x in _l or []:
            if _x not in _niv: erreur(f"rubriques/cours-prerequis {_c} : chapitre inconnu {_x}")
            elif _niv[_x] not in PRECEDENT.get(_niv[_c], []): erreur(f"rubriques/cours-prerequis {_c} : {_x} n'est pas du niveau juste en dessous")
# Les exercices d'une feuille peuvent être rangés dans rubriques/exercices/<feuille>.yaml (une liste).
# L'index du moteur des annales est rangé par session dans rubriques/annales-index/AAAA.yaml.
if 'annales-index' in rubriques:
    AI = rubriques['annales-index']; AI['sujets'] = AI.get('sujets') or []
    for f in sorted(glob.glob('rubriques/annales-index/*.yaml')):
        AI['sujets'] += yaml.safe_load(open(f, encoding='utf-8')) or []
    urls = [x['sujet'] for x in AI['sujets']]
    for u in set(x for x in urls if urls.count(x) > 1): erreur(f"rubriques/annales-index : sujet en double {u}")
if 'exercices' in rubriques:
    E = rubriques['exercices']; E.setdefault('exercices', [])
    for f in sorted(glob.glob('rubriques/exercices/*.yaml')):
        E['exercices'] += yaml.safe_load(open(f, encoding='utf-8')) or []
    ids = [e['id'] for e in E['exercices']]
    for i in set(x for x in ids if ids.count(x) > 1): erreur(f"rubriques/exercices : id en double {i}")
    for fe in E.get('feuilles', []):
        les = [e for e in E['exercices'] if e['feuille'] == fe['id']]
        if les:
            fe['nombre'] = len(les)
            fe['etoiles'] = [sum(1 for e in les if e['etoiles'] == k) for k in (1, 2, 3, 4)]
            fe['parties'] = list(dict.fromkeys(e['partie'] for e in les))
        for champ in ('pdf_enonce', 'pdf_corrige'):
            if fe.get(champ) and not os.path.isfile(fe[champ]):
                erreur(f"rubriques/exercices {fe['id']} : fichier introuvable {fe[champ]}")
    for e in E['exercices']:
        e['mots_cles'] = [m.strip().lower() if m.strip() != 'Python' else m for m in e.get('mots_cles', [])]
    # Grands thèmes (demande de l'auteur, 26 nov.) : les mots-clés des feuilles sont fins (« loi binomiale »,
    # « convergence en loi »…) ; chaque exercice reçoit aussi le grand thème de chacun de ses nœuds, d'après le graphe
    # qui contient le nœud (THEME_GRAPHE), sauf exception par nœud (THEME_NOEUD, liste vide : aucun grand thème).
    # Au lycée (Seconde, Première, Terminale), les vecteurs du graphe d'algèbre linéaire sont « vecteurs ».
    THEME_GRAPHE = {
        'proba': 'probabilités', 'mart': 'probabilités',
        'alglin': 'algèbre linéaire', 'v-det': 'algèbre linéaire', 'ac-reduction': 'algèbre linéaire',
        'lie': 'algèbre linéaire',
        'ar-deriv': 'dérivation', 'ar-suites': 'suites', 'ar-exp': 'exponentielle et logarithme',
        'ar-trigo': 'trigonométrie', 'ar-riemann': 'intégration', 'mes': 'intégration', 'anf-lp': 'intégration',
        'ar-asymptotique': 'analyse asymptotique', 'continuite': 'continuité', 'ar-topo': 'topologie',
        'met': 'topologie', 'top': 'topologie', 'grtop': 'topologie',
        'topalg': 'topologie algébrique', 'topalg-revetements': 'topologie algébrique',
        'topalg-van-kampen': 'topologie algébrique', 'hom-cellulaire': 'topologie algébrique', 'anf-continues': 'suites et séries de fonctions',
        'z': 'arithmétique', 'z-polynomes': 'polynômes', 'c': 'nombres complexes',
        'alg': 'structures algébriques', 'gf': 'structures algébriques', 'ac': 'structures algébriques',
        'ac-modules': 'structures algébriques',
        'galois': 'théorie de Galois', 'galois-cyclotomie': 'théorie de Galois', 'geoalg': 'théorie de Galois',
        'cdiff': 'calcul différentiel', 'cdiff-quadratiques': 'calcul différentiel', 'cdiff-lagrange': 'calcul différentiel',
        'edo': 'équations différentielles', 'edo-changement': 'intégration', 'edp': 'équations aux dérivées partielles',
        'fourier': 'analyse de Fourier', 'anf': 'analyse fonctionnelle', 'anc': 'séries entières',
        'rel': 'ensembles et applications', 'zf': 'ensembles et applications', 'ord': 'ensembles et applications',
        'log': 'logique', 'geod': 'géométrie différentielle',
        'edo-courbes': 'géométrie différentielle', 'edo-surfaces': 'géométrie différentielle', 'tan-reciprocite': 'arithmétique',
        'q': 'ensembles de nombres', 'r': 'ensembles de nombres'}
    THEME_NOEUD = {
        'cx-exponentielle': ['nombres complexes'], 'cx-pi': ['nombres complexes', 'trigonométrie'],
        'me-produit-scalaire': ['produit scalaire'], 'fq-orthogonalite': ['produit scalaire'],
        'fq-bases-orthogonales': ['produit scalaire'],
        'f-autoadjoints': ['algèbre linéaire'], 'f-spectral-fini': ['algèbre linéaire'],
        'f-evn': ['topologie'], 'f-compacts': ['topologie'],
        'f-hilbert': ['espaces de Hilbert'], 'f-bases-hilbertiennes': ['espaces de Hilbert'],
        'f-riesz': ['espaces de Hilbert'], 'f-operateurs': ['espaces de Hilbert'],
        'fo-caracteristiques': ['analyse de Fourier', 'probabilités'], 'fo-loi-esperances': ['probabilités'],
        'fo-tcl': ['probabilités'], 'fo-levy': ['probabilités'],
        'n-sommes': ['sommes'], 'n-recurrence': ['récurrence'], 'n-recdef': ['récurrence'], 'n-fini': ['dénombrement'],
        'n-operations': [], 'n': [],
        'ar-corps': ['ensembles de nombres'], 'ar-archimede': ['ensembles de nombres'], 'ar-tfa': ['intégration'],
        'ar-bw': ['suites'], 'ar-cauchy': ['suites'], 'as-series': ['séries'],
        'cx-series-entieres': ['séries entières'], 'cx-derivation-series': ['séries entières'],
        'cx-convergence-uniforme': ['suites et séries de fonctions'], 'cx-suites': ['nombres complexes'],
        'cv-changement': ['intégration'], 'cv-polaires': ['intégration'], 'cv-gaussienne': ['intégration'],
        'ds-regularisation': ['intégration'], 'ds-parametre': ['intégration']}
    LYCEE = {'s', 'p', 't'}
    def grands_themes(e):
        niv = e['id'].split('-')[0]
        for v in e.get('noeuds') or []:
            if v in THEME_NOEUD: yield from THEME_NOEUD[v]; continue
            g = v if v in G else (noeuds[v]['graphe'] if v in noeuds else None)
            t = THEME_GRAPHE.get(g)
            if t == 'algèbre linéaire' and niv in LYCEE: t = 'vecteurs'
            if t: yield t
    for e in E['exercices']:
        for t in grands_themes(e):
            if t not in e['mots_cles']: e['mots_cles'].append(t)
    # Atelier Python sous l'énoncé : niveau python (gabarit), ou exercice qui demande de programmer en Python (énoncé
    # qui nomme Python, un programme ou une bibliothèque de calcul, ou contient un bloc de code Python).
    PY = re.compile(r'\bPython\b|\bprogramm|\bscript\b|\b(?:numpy|scipy|matplotlib|sympy)\b|```python', re.I)
    # Exercices numériques qui ne nomment pas Python mais s'y prêtent, ajoutés à la demande de l'auteur.
    PY_AUSSI = {'l3-cd-07-02', 'l3-cd-07-13'}
    for e in E['exercices']:
        if PY.search(e.get('enonce') or '') or e['id'] in PY_AUSSI: e['python'] = True
    # « Dans le cours » des cartes d'exercice : parties du cours concernées (indices du sommaire), calculées par
    # outils/exercices_cours.py et rangées dans outils/exercices-cours.json.
    if os.path.isfile('outils/exercices-cours.json'):
        EC = json.load(open('outils/exercices-cours.json', encoding='utf-8'))
        cours_ids = {c['id']: c for c in (rubriques.get('cours') or {}).get('cours', [])}
        cours_f = {fe['id']: fe.get('cours') for fe in E.get('feuilles', [])}
        for e in E['exercices']:
            c = cours_ids.get(cours_f.get(e['feuille']))
            l = [i for i in EC.get(e['id'], []) if c and isinstance(i, int) and 0 <= i < len(c.get('sommaire') or [])]
            if len(l) != len(EC.get(e['id'], [])): avertissements.append(f"outils/exercices-cours.json : {e['id']} renvoie hors du sommaire de son cours")
            if l: e['cours_parties'] = l
# Programmes officiels (vue « Programme » des Annales, MEMO_atlas_annales.md §45) : la liste dans
# rubriques/annales-programmes.yaml, le texte de chaque programme dans rubriques/annales-programmes/<id>.yaml.
# Chaque point renvoie à des sections de cours (« chapitre:rang du sommaire », à partir de 1), à des exercices
# et à des thèmes d'annales : tous doivent exister.
if 'annales-programmes' in rubriques:
    AP = rubriques['annales-programmes']
    _cours = {c['id']: c for c in (rubriques.get('cours') or {}).get('cours', [])}
    _ex = {e['id'] for e in (rubriques.get('exercices') or {}).get('exercices', [])}
    _th = {t['id'] for t in (rubriques.get('annales-themes') or {}).get('themes', [])}
    _ids = []
    for p in AP.get('programmes') or []:
        _ids.append(p['id'])
        f = f"rubriques/annales-programmes/{p['id']}.yaml"
        if not os.path.isfile(f): erreur(f"rubriques/annales-programmes : fichier introuvable {f}"); continue
        p.update({k: v for k, v in (yaml.safe_load(open(f, encoding='utf-8')) or {}).items() if k != 'id'})
        for i, s in enumerate(p.get('sections') or [], 1):
            for b in s.get('blocs') or []:
                for pt in b.get('points') or []:
                    ou = f"rubriques/annales-programmes/{p['id']} section {i} « {str(pt.get('contenu', ''))[:40]} »"
                    for c in pt.get('cours') or []:
                        ch, _, r = str(c).partition(':')
                        if ch not in _cours: erreur(f"{ou} : chapitre inconnu {c}")
                        elif not r.isdigit() or not 1 <= int(r) <= len(_cours[ch].get('sommaire') or []): erreur(f"{ou} : section hors du sommaire {c}")
                    for e in pt.get('ex') or []:
                        if e not in _ex: erreur(f"{ou} : exercice inconnu {e}")
                    for t in pt.get('themes') or []:
                        if t not in _th: erreur(f"{ou} : thème d'annales inconnu {t}")
    # Veille des cours (MEMO_atlas_annales.md §45) : reference-cours.json garde les sommaires des chapitres et le
    # nombre d'exercices de chaque feuille au moment de la dernière liaison. Une section renommée ou déplacée (un
    # lien « chapitre:rang » viserait alors une autre section), un chapitre ou une feuille nouveaux ou enrichis
    # sont signalés : les programmes sont à relier de nouveau pour ces chapitres.
    _rf = 'rubriques/annales-programmes/reference-cours.json'
    if os.path.isfile(_rf):
        _ref = json.load(open(_rf, encoding='utf-8'))
        _nf = {}
        for e in (rubriques.get('exercices') or {}).get('exercices', []): _nf[e['feuille']] = _nf.get(e['feuille'], 0) + 1
        _neufs, _changes, _feuilles = [], [], []
        for cid, c in _cours.items():
            som = [str(x) for x in (c.get('sommaire') or [])]
            if cid not in _ref.get('cours', {}): _neufs.append(cid)
            elif som != _ref['cours'][cid]: _changes.append(cid)
        for fid, n in _nf.items():
            if n != _ref.get('feuilles', {}).get(fid): _feuilles.append(fid)
        if _neufs: avert(f"programmes des annales : chapitres nouveaux, à relier aux programmes : {', '.join(sorted(_neufs))}")
        if _changes: avert(f"programmes des annales : sommaire modifié depuis la liaison (vérifier les liens « chapitre:rang ») : {', '.join(sorted(_changes))}")
        if _feuilles: avert(f"programmes des annales : feuilles d'exercices nouvelles ou enrichies, à relier : {', '.join(sorted(_feuilles))}")
    for fam, fils in (AP.get('filieres') or {}).items():
        for fil, l in (fils or {}).items():
            for x in l or []:
                if x not in _ids: erreur(f"rubriques/annales-programmes : programme inconnu {x} ({fam}, {fil})")
for nom, r in rubriques.items(): verifie_rubrique(nom, r, '')
# Vidéos de cours (videos/catalogue.json, MEMO_atlas_videos.md §10) : chaque vidéo du catalogue est rattachée à son
# chapitre, qui reçoit alors le bouton « Vidéo » et le lecteur de la rubrique Cours. `en_ligne` n'est mis à vrai
# qu'une fois <fichier>.mp4 et <fichier>.jpg réellement servis dans /videos/ par l'hébergement.
if os.path.exists('videos/catalogue.json'):
    _cours = {c['id']: c for c in (rubriques.get('cours', {}).get('cours') or [])}
    for _v in json.load(open('videos/catalogue.json', encoding='utf-8')).get('videos') or []:
        if _v.get('cours') not in _cours: erreur(f"videos/catalogue.json : chapitre inconnu {_v.get('cours')}"); continue
        if not _v.get('en_ligne'): continue          # fichiers pas encore sur l'hébergement : ni bouton ni lecteur
        if not (_v.get('fichier') and _v.get('duree') and _v.get('reperes')): erreur(f"videos/catalogue.json {_v['cours']} : fichier, duree ou reperes manquant"); continue
        if any(not (0 <= t < _v['duree']) for t, _ in _v['reperes']): erreur(f"videos/catalogue.json {_v['cours']} : repère hors de la durée")
        _cours[_v['cours']]['video'] = {k: _v[k] for k in ('fichier', 'duree', 'reperes', 'youtube') if _v.get(k)}
if 'exercices' in rubriques and 'cours' in rubriques:
    ids_cours = {c['id'] for c in rubriques['cours'].get('cours', [])}
    ids_feuilles = {f['id'] for f in rubriques['exercices'].get('feuilles', [])}
    for c in rubriques['cours'].get('cours', []):
        if c.get('exercices') and c['exercices'] not in ids_feuilles:
            erreur(f"rubriques/cours {c['id']} : feuille inconnue {c['exercices']}")
    for fe in rubriques['exercices'].get('feuilles', []):
        if fe.get('cours') and fe['cours'] not in ids_cours:
            erreur(f"rubriques/exercices {fe['id']} : cours inconnu {fe['cours']}")
    for e in rubriques['exercices'].get('exercices', []):
        if e['feuille'] not in ids_feuilles:
            erreur(f"rubriques/exercices {e['id']} : feuille inconnue {e['feuille']}")
for c in rubriques.get('cours', {}).get('cours', []):
    for champ in ('pdf', 'tex'):
        if c.get(champ) and not os.path.isfile(c[champ]):
            erreur(f"rubriques/cours {c['id']} : fichier introuvable {c[champ]}")
# Cours : identifiants uniques, niveau déclaré, chapitres liés existants, numéros distincts par niveau.
if 'cours' in rubriques:
    Cr = rubriques['cours']
    ids_c = [c['id'] for c in Cr.get('cours', [])]
    for i in sorted(set(x for x in ids_c if ids_c.count(x) > 1)): erreur(f"rubriques/cours : id en double {i}")
    ids_niv = {n['id'] for n in Cr.get('niveaux', [])}
    vus = set()
    for c in Cr.get('cours', []):
        if c.get('niveau') not in ids_niv: erreur(f"rubriques/cours {c['id']} : niveau inconnu {c.get('niveau')}")
        for l in c.get('liens') or []:
            if l not in ids_c or l == c['id']: erreur(f"rubriques/cours {c['id']} : lien invalide {l}")
        if c.get('chapitre'):   # dans un niveau rangé par UE (Licence), la numérotation recommence à chaque UE
            cle = (c['niveau'], c.get('ue'), c['chapitre'])
            if cle in vus: erreur(f"rubriques/cours {c['id']} : chapitre {c['chapitre']} déjà pris au niveau {c['niveau']}{' dans l’UE ' + c['ue'] if c.get('ue') else ''}")
            vus.add(cle)
        for champ in ('fiche',):
            if c.get(champ) and not os.path.isfile(c[champ]): erreur(f"rubriques/cours {c['id']} : fichier introuvable {c[champ]}")
        # Pages de début des parties du sommaire (outils/pages_sommaire.py) : une par partie, croissantes,
        # dans le PDF. Un PDF déposé avec un sommaire sans ces pages n'est qu'un avertissement.
        sp = c.get('sommaire_pages')
        if sp is not None:
            if not (isinstance(sp, list) and len(sp) == len(c.get('sommaire') or []) and all(isinstance(x, int) for x in sp)):
                erreur(f"rubriques/cours {c['id']} : sommaire_pages doit donner un entier par partie du sommaire")
            elif sp != sorted(sp) or sp[0] < 1 or (c.get('pages') and sp[-1] > c['pages']):
                erreur(f"rubriques/cours {c['id']} : sommaire_pages {sp} non croissant ou hors du PDF")
        elif c.get('pdf') and c.get('sommaire'):
            avert(f"rubriques/cours {c['id']} : sommaire sans pages (python3 outils/pages_sommaire.py --ecrire {c['id']})")
    # Unités d'enseignement (clé ues, niveaux de Licence) : niveau déclaré, semestre, fichiers, prérequis ; chaque
    # chapitre qui porte un champ ue renvoie à une UE de son niveau.
    ues = {u['id']: u for u in Cr.get('ues') or []}
    for u in Cr.get('ues') or []:
        if u.get('niveau') not in ids_niv: erreur(f"rubriques/cours UE {u['id']} : niveau inconnu {u.get('niveau')}")
        if not isinstance(u.get('semestre'), int): erreur(f"rubriques/cours UE {u['id']} : semestre (entier) manquant")
        for champ in ('pdf_complet', 'fiches'):
            if u.get(champ) and not os.path.isfile(u[champ]): erreur(f"rubriques/cours UE {u['id']} : fichier introuvable {u[champ]}")
        for x in u.get('prerequis') or []:
            if x not in ids_c: erreur(f"rubriques/cours UE {u['id']} : prérequis inconnu {x}")
    for c in Cr.get('cours', []):
        if c.get('ue') and (c['ue'] not in ues or ues[c['ue']].get('niveau') != c.get('niveau')):
            erreur(f"rubriques/cours {c['id']} : UE inconnue ou d'un autre niveau {c['ue']}")
# Nouveautés (domaine À propos – Contact) : forme des entrées, et filet de sécurité contre les ajouts
# non annoncés. Est « annonçable » : une théorie de l'édifice, un cours ou une feuille déposés, une session
# d'annales. Un tel élément doit figurer dans le socle (rubriques/nouveautes/socle.yaml : ce qui était en
# ligne à l'ouverture de la rubrique), ou être couvert par une entrée (champ couvre, ou un de ses liens).
# Un oubli n'est qu'un avertissement ; une correction ne crée aucun identifiant, donc ne déclenche rien.
if 'nouveautes' in rubriques:
    NV = rubriques['nouveautes']; NV.setdefault('entrees', [])
    RUBS = {'edifice', 'cours', 'exercices', 'annales', 'activites', 'site'}
    cours_ids = {c['id'] for c in rubriques.get('cours', {}).get('cours', [])}
    feuil_ids = {f['id'] for f in rubriques.get('exercices', {}).get('feuilles', [])}
    racine_ids = {n['id'] for n in yaml.safe_load(open('contenu/edifice.yaml', encoding='utf-8'))['noeuds']}
    couverts, prec, ids_nv = set(), '9999', set()
    for k, e in enumerate(NV['entrees']):
        ou = f"rubriques/nouveautes entrée {k + 1} ({e.get('titre', '?')})"
        d = str(e.get('date', ''))
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', d): erreur(f"{ou} : date absente ou mal écrite (\"AAAA-MM-JJ\", entre guillemets)")
        elif d > prec: erreur(f"{ou} : les entrées vont de la plus récente à la plus ancienne")
        else: prec = d
        if e.get('rubrique') not in RUBS: erreur(f"{ou} : rubrique inconnue {e.get('rubrique')}")
        if not e.get('titre') or not e.get('texte'): erreur(f"{ou} : titre et texte sont obligatoires")
        couverts.update(e.get('couvre') or [])
        # Identifiant stable de l'entrée (pastille « nouveau », fil RSS) : champ id, sinon empreinte de la date et du titre.
        if not e.get('id'): e['id'] = hashlib.sha1(f"{d}|{e.get('titre', '')}".encode('utf-8')).hexdigest()[:10]
        if e['id'] in ids_nv: erreur(f"{ou} : identifiant en double ({e['id']}) : deux entrées de même date et de même titre")
        ids_nv.add(e['id'])
        if e.get('publie') is not None and not (re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(e['publie'])) and str(e['publie']) >= d): erreur(f"{ou} : publie doit être une date \"AAAA-MM-JJ\" postérieure ou égale à date")
        for l in e.get('liens') or []:
            a = str(l.get('ancre', '')); m = a.split('/')
            if not l.get('nom'): erreur(f"{ou} : lien sans nom ({a})")
            if a in ('accueil', 'edifice', 'edifice/etat', 'cours', 'exercices', 'annales', 'nouveautes', 'a-propos', 'index'): pass
            elif m[0] == 'cours' and len(m) == 2:
                if m[1] not in cours_ids: erreur(f"{ou} : cours inconnu {m[1]}")
                couverts.add(m[1])
            elif m[:2] == ['cours', 'ue'] and len(m) == 3:   # page d'une UE (2 déc. 2026)
                if m[2] not in {u['id'] for u in rubriques.get('cours', {}).get('ues') or []}: erreur(f"{ou} : UE inconnue {m[2]}")
            elif m[:2] == ['exercices', 'feuille'] and len(m) == 3:
                if m[2] not in feuil_ids: erreur(f"{ou} : feuille inconnue {m[2]}")
                couverts.add(m[2])
            elif m[0] in ('exercices', 'annales'): pass
            elif m[0] == 'activites':   # rubrique Activités : #activites, #activites/<groupe>, #activites/<id>
                _act = rubriques.get('activites') or {}
                if len(m) > 2 or (len(m) == 2 and m[1] not in {x.get('id') for x in (_act.get('activites') or []) + (_act.get('groupes') or [])}):
                    erreur(f"{ou} : activité inconnue {a}")
            elif m[0] == 'lexique' and (len(m) == 1 or (len(m) == 2 and m[1] in lex)): pass   # #lexique, #lexique/<id>
            elif a.split('.')[0] in G or a in noeuds:
                couverts.add(a.split('.')[-1])
            else: erreur(f"{ou} : ancre inconnue {a}")
    socle_f = 'rubriques/nouveautes/socle.yaml'
    socle = set((yaml.safe_load(open(socle_f, encoding='utf-8')) or {}).get('ids') or []) if os.path.isfile(socle_f) else set()
    annoncables = set(racine_ids)
    annoncables |= {c['id'] for c in rubriques.get('cours', {}).get('cours', []) if c.get('statut') == 'depose'}
    annoncables |= {f['id'] for f in rubriques.get('exercices', {}).get('feuilles', []) if f.get('statut') == 'depose'}
    annoncables |= {f"annales-{x['annee']}" for x in rubriques.get('annales', {}).get('sujets', []) if x.get('annee')}
    oublis = sorted(annoncables - socle - couverts)
    if oublis: avert(f"nouveautés non annoncées (rubriques/nouveautes.yaml, champ couvre) : {', '.join(oublis)}")
if erreurs:
    print("ERREURS :"); [print("  -", e) for e in erreurs]; sys.exit(1)
sortie['rubriques'] = rubriques

import os; os.makedirs('construction', exist_ok=True)
json.dump(sortie, open('construction/donnees.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for a in avertissements: print("avertissement :", a)
print(f"OK : {len(noeuds)} nœuds, {len(lex)} termes, {len(G)} graphes.")
