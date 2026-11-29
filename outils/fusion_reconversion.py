#!/usr/bin/env python3
"""Reconversion d'une feuille sans perdre ce qui a été retouché sur le site (29 nov. 2026).

Usage : python3 outils/fusion_reconversion.py NOUVELLE.yaml  > rubriques/exercices/f-….yaml
  NOUVELLE.yaml : sortie de tex2exos.py pour la feuille (mêmes identifiants, dans le même ordre).
La feuille en ligne (rubriques/exercices/<feuille>.yaml) donne les métadonnées : types, mots-clés, nœuds, notions et
source (corrigées à la main : étiquetage, sources lisibles, notes de travail retirées). La nouvelle conversion donne le
texte, les pages, la partie, les étoiles et le titre (le titre en ligne est gardé si le .tex n'en a plus ; une ligne
en gras qui répète le titre en tête d'énoncé est alors ôtée). Les écarts sont écrits sur la sortie d'erreur."""
import sys, os, re, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tex2exos import vers_yaml, ETOILES_SITE

B = yaml.safe_load(open(sys.argv[1], encoding='utf-8'))
fid = B[0]['feuille']
A = yaml.safe_load(open(f'rubriques/exercices/{fid}.yaml', encoding='utf-8'))
if [a['id'] for a in A] != [b['id'] for b in B]:
    sys.exit(f'{fid} : numérotation différente, fusion impossible (comparer les énoncés et renuméroter les EXTRA des meta)')
out = []
for a, b in zip(A, B):
    e = {'id': a['id'], 'feuille': a['feuille'], 'numero': a['numero']}
    ti = b.get('titre') or a.get('titre')
    if ti: e['titre'] = ti
    e['partie'] = b['partie']
    e['etoiles'] = b['etoiles'] or ETOILES_SITE.get(a['id'], 0)
    for k in ('types', 'mots_cles', 'noeuds', 'notions'): e[k] = a[k]
    if a.get('source'): e['source'] = a['source']
    e['page_enonce'], e['page_corrige'] = b['page_enonce'], b['page_corrige']
    e['enonce'], e['corrige'] = b['enonce'].rstrip('\n'), b['corrige'].rstrip('\n')
    for k in ('enonce', 'corrige'):
        m = re.match(r'\*\*([^*\n]+)\*\*\n\n', e[k])
        if m and ti and m.group(1).strip().rstrip('.') == ti.strip().rstrip('.'): e[k] = e[k][m.end():]
    for k in ('titre', 'partie', 'etoiles', 'page_enonce', 'page_corrige'):
        if a.get(k) != e.get(k): sys.stderr.write(f"{a['id']} {k} : {a.get(k)!r} → {e.get(k)!r}\n")
    if (a.get('source') or '') != (b.get('source') or ''): sys.stderr.write(f"{a['id']} source gardée ; la conversion propose : {b.get('source')!r}\n")
    out.append(e)
print(vers_yaml(out))
