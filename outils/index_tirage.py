"""Contrôle par tirage des renvois de cours de l'Index (MEMO_atlas_apropos.md §105).
Usage, après sh construire.sh : python3 outils/index_tirage.py <graine> <nombre>
Pour chaque renvoi tiré (terme relevé dans un bloc Définition), affiche le texte de la page du PDF autour du terme :
on vérifie à la lecture que le terme y est bien défini. Objectif : aucun faux sur 100."""
import json, random, yaml, re, sys, unicodedata
import pdfplumber
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
d=json.load(open(R+'site/cours-termes.json'))
C={c['id']:c for c in yaml.safe_load(open(R+'rubriques/cours.yaml',encoding='utf-8'))['cours']}
tous=[(k,t[0],t[1]) for k,v in d.items() for t in v if t[2]]
random.Random(int(sys.argv[1])).shuffle(tous)
norm=lambda s: re.sub(r'\s+',' ',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
cache={}
for k,t,p in tous[:int(sys.argv[2])]:
    f=R+C[k]['pdf']
    if f not in cache: cache[f]=pdfplumber.open(f)
    txt=norm(cache[f].pages[p-1].extract_text() or '')
    cle=norm(re.sub(r'\s*\(.*\)$','',t)); mots=cle.split()
    occ=[m.start() for m in re.finditer(re.escape(cle),txt)] or [m.start() for m in re.finditer(re.escape(mots[0][:5]),txt)]
    bon=[j for j in occ if 'definition' in txt[max(0,j-350):j]]
    i=(bon or occ or [-1])[0]
    ctx=txt[max(0,i-110):i+len(cle)+70] if i>=0 else '?? '+txt[:150]
    print(f'{k} p{p} [{t}] :: {ctx}')
