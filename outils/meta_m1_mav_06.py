"""Métadonnées proposées pour la feuille Master 1, UE Mathématiques avancées, chapitre 6 (Axiome du choix et lemme de Zorn)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'lemme de Zorn', ['o-zorn', 'od-chaines'], ['lemme-zorn', 'element-maximal']), (4, 7, 'bases et supplémentaires', ['o-zorn'], ['base-vectorielle']), (8, 10, 'convexité et séparation', ['f-hahn-banach'], [])]
R = [('idéal maximal', 'idéal maximal', ['a-premier-maximal'], ['ideal-maximal']), ('fonction de choix|axiome du choix', 'axiome du choix', ['zf-choix'], ['axiome-choix'])]
FOND = ['o-zorn']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
