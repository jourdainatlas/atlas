"""Métadonnées proposées pour la feuille Master 1, UE Analyse complexe, annexe (La fonction zêta et l'hypothèse de Riemann)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'prolongement de zêta, équation fonctionnelle', ['nb-zeta'], ['fonction-zeta']), (6, 6, 'théorème des nombres premiers', ['nb-tnp'], ['fonction-zeta', 'nombre-premier']), (7, 7, 'équation fonctionnelle de zêta', ['nb-zeta'], ['fonction-zeta'])]
R = [('\\\\Gamma', 'fonction Gamma', ['nb-euler'], [])]
FOND = ['nb-zeta']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
