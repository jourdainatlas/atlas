# Mémo ATLAS — complément : rubrique Activités

> Complément de `MEMO_atlas.md` (à lire d'abord, section 0). Ce mémo décrit la rubrique des activités
> interactives : pages où l'on manipule une figure ou un paramètre avant de lire l'énoncé et la démonstration.
> Sections numérotées à partir de 117 (numérotation commune à tous les mémos).
>
> **RÈGLE PERMANENTE (auteur, 12 nov. 2026) : relecture indépendante automatique.** Toute pièce ou fabrique
> nouvelle ou modifiée de « Raisonner » et de « Dix calculs » est relue par un agent indépendant (lecture
> seule) AVANT publication, sans attendre que l'auteur le demande. `node outils/activites_raisonner.mjs`
> l'impose : il liste ce qui reste à relire et échoue tant que le registre n'est pas à jour (§156). Même règle,
> sans registre, pour tout autre contenu mathématique nouveau de la rubrique (texte d'une exploration,
> démonstration d'un casse-tête).

### 117. La rubrique (11 nov. 2026)

**Domaine de la conversation.** `rubriques/activites.yaml`, le dossier `activites/`, `lecture-activites.mjs`,
ce mémo, tout outil `outils/activites_*` ; dans `gabarit.html`, `pageActivites`, `activitesMonter`,
`activitesEnCours`, les styles `.activites-…`, le symbole `sym-activites`, la ligne `activites` de `RUBRIQUES`,
l'entrée du menu et la carte de l'accueil. Dans `rendu.mjs` (commun), trois ajouts locaux : la copie de
`activites/` vers `site/activites/` avec l'empreinte `Dsite.vActivites`, l'appel de `pagesActivites`, et
l'entrée `activites` de `RUBRIQUES_PARTAGE`. Dans `construire.py` (commun), une branche de la vérification des
liens des Nouveautés reconnaît les ancres `activites`, `activites/<groupe>` et `activites/<id>`.

**Nom.** « Activités », identifiant `activites`. L'auteur avait demandé d'autres idées (proposées :
Explorations, Planches, Expériences) et n'a pas tranché ; la rubrique a été publiée sous « Activités », qu'il
disait bien aimer. Un changement de nom toucherait l'identifiant, donc les adresses, le dossier et les préfixes.

**Adresses.** `#activites` (toutes les activités), `#activites/<groupe>` (les activités d'un groupe),
`#activites/<id>` (une activité). Un identifiant de groupe ne doit pas être celui d'une activité.

**Navigation (demandes successives de l'auteur, 11 nov.).** En haut de page, des onglets en forme
d'intercalaires de classeur tournés vers le haut, dans l'ordre du catalogue : « Toutes », puis un intercalaire
par *groupe* d'activités (aujourd'hui « Explorations », qui réunit les deux explorables de visualisation ; le
nombre d'activités est affiché) et un intercalaire par activité *sans groupe* (« Atelier de construction »),
qui s'ouvre directement. Les activités d'un groupe ne sont pas des onglets.
Sur téléphone (≤ 640 px), les intercalaires passent à la ligne et se partagent la largeur, pour être tous visibles
d'emblée : le défilement latéral, que rien ne signalait, cachait des groupes (demande de l'auteur, 12 nov., faite
depuis le domaine À propos – apparence).

**Couleurs changées le 13 nov. par le domaine À propos, sur décision de l'auteur** (MEMO_atlas_apropos.md §78) : le
parcours du jour est en rouge, celui du logo (`couleur: marque`), et il a une pastille d'accès dans la barre du haut,
qui relit `atlas-parcours` et `atlas-compte-est-bon` (prévenir ce domaine si le format de ces mémoires ou la liste
des six étapes change). Le groupe Raisonner passe du rouge à l'or (`--activites-raison` ; teinte `raison`), dans
`raisonner.js` et dans les liserés de `parcours.js`. Le rouge reste la couleur des fautes dans les jeux.

**Signalé par le domaine À propos – apparence (12 nov., demande de l'auteur).** (1) Page de lecture par groupe : fait le 17 nov., §165. (2) Fait le 12 nov.
par le domaine À propos : la rubrique a son image d'aperçu (`apercu-activites.png`) et chaque activité la sienne,
bâtie sur sa vignette (`apercu` passé à `page()` dans lecture-activites.mjs ; MEMO_atlas_apropos.md §77). Une page
de groupe, quand elle existera, recevra la sienne de la même façon. **Après l'ajout d'une activité, ou un changement
de titre, de niveau ou de vignette : suivre MEMO_atlas.md §0, point 9** (la construction le rappelle).
La page du groupe (`#activites/explorations`) les présente en cartes, avec deux filtres à puces, par niveau et
par domaine, dans l'esprit de la banque d'exercices (demande de l'auteur, les explorations devant devenir
nombreuses) : état dans `pageActivites.filtre`, clic géré par un écouteur délégué qui appelle
`rafraichirRubrique`, seules les valeurs présentes sont proposées. Une activité ouverte dans un groupe porte une
barre `.activites-sous` : retour à la liste, activité précédente, activité suivante (le sous-menu qui citait
toutes les activités ne tenait plus au-delà de quelques-unes). Une activité sans groupe n'a rien de cela. Versions écartées par l'auteur : un intercalaire
par activité, puis un découpage par domaine mathématique (« Analyse », « Géométrie »), qui créait un sous-menu à
une seule entrée pour l'atelier. Les intercalaires sont en olive, couleur de la rubrique, sauf « Toutes », en gris. Le domaine mathématique ne
colore plus les intercalaires mais, à la demande de l'auteur, les entrées du sous-menu et les cartes des
explorations (champ `domaine` : analyse en vert, géométrie en violet, algèbre en orange, nombres et probabilités
en bleu, comme les familles de l'édifice) ; une activité sans domaine reste en olive. Sur
téléphone, la rangée d'intercalaires défile horizontalement dans son cadre ; la page ne déborde pas.

**Repères.** Couleur de la rubrique : `--c-ord` (olive), la seule couleur de thème qu'aucune rubrique
n'employait. Symbole : une courbe dans un cadre, un point que l'on déplace, un curseur (trois nuances obtenues
par opacité, classes `.activites-sy1` à `3`). Menu : après Annales. Accueil : cinquième carte de « Les
rubriques ». D'abord seule sur une deuxième ligne, ce que l'auteur a refusé : à partir de 1040 px de large, les
cinq cartes tiennent sur une ligne (`repeat(5, 1fr)`, cartes resserrées : titre 19 px, nombre 21 px, texte
14,5 px), et le texte de la carte Annales a été raccourci à sa demande (plus de liste des banques de concours).
En dessous de 1040 px, la grille d'origine s'applique (3 + 2 sur tablette, une colonne sur téléphone). L'encadré « Par curiosité » de « Par où commencer ? » (domaine À propos)
n'a pas été modifié : la proposition d'y mettre un lien vers les activités attend la réponse de l'auteur. La
barre de rubriques des pages de lecture (`lecture.mjs`, domaine À propos) ne cite pas encore « Activités ».

**Catalogue : `rubriques/activites.yaml`.** `intro` ; `groupes` (`id`, `titre`, `intro`) ; `activites` (`id`,
`titre`, `onglet`, `niveau` (texte affiché), `niveaux` (identifiants, pour le filtre), `resume`, `texte`,
`cours`, `noeuds`, `groupe` ou rien, `domaine`) ; `niveaux` et `domaines` (`id`, `titre`) : listes des filtres.
`construire.py` vérifie les `noeuds` comme pour toute rubrique ; `rendu.mjs` compose `intro`, `resume` et
`texte`. Les identifiants de `cours` et de `groupe` ne sont vérifiés par personne : les relire à la main.

**Une activité = un module.** `activites/<id>.js` exporte `css` (styles, précédés des styles communs), `html`
(texte et cadres des figures) et `monter()`, qui lance les figures et rend la fonction qui les arrête. Rien de
cela n'est dans `gabarit.html` : `activitesMonter` importe le module (`import('./activites/<id>.js?v=…')`)
quand un cadre `.activites-act[data-act]` apparaît dans `#rubrique` (un MutationObserver propre à la rubrique
le surveille, pour ne pas toucher `afficherRubrique`, qui est commun), pose une balise `<style>`, insère le
HTML, appelle `monter()`. Quand le cadre disparaît (autre activité, autre rubrique, retour à l'édifice), les
styles sont retirés et les figures arrêtées. La page d'accueil ne s'alourdit donc que du code de la rubrique
(environ 10 Ko) ; les trois modules pèsent 26 à 43 Ko.

**`activites/commun.js`.** Les styles communs (`css`), tous préfixés par `.activites-act`, et `bac()`. Les
figures lisent leurs couleurs dans des variables de `:root` (`--sheet`, `--ink`, `--sec`, `--tan`, `--mark`,
`--free`, `--semi`, `--ok`, `--hl`…) : elles sont branchées là sur celles du site, si bien que le clair et le
sombre suivent le bouton du site. Code couleur : orange = ce qui varie ou échoue (sécante, terme hors de la
bande, point libre ; #ad5900 en clair pour le contraste, `--c-alg` en sombre) ; vert `--c-ana` = ce qui est
acquis (tangente, bande, propriété vérifiée) ; bleu `--c-nb` = les mesures ; violet `--c-geo` = point lié à une
ligne. Le rouge reste réservé : le seul rouge est le filet de l'encadré de la définition de la limite.
`bac()` rend des doublures de `window`, `MutationObserver` et `ResizeObserver` qui retiennent chaque
abonnement, et `demonter()` qui les annule tous. Raison : les prototypes s'abonnent à la fenêtre sans jamais se
désabonner, ce qui est sans conséquence dans une page autonome mais pas dans un site à une seule page
(l'atelier interceptait Ctrl+Z partout après sa première ouverture). Le module déclare ces trois noms en tête
de `monter()` ; le code des figures les emploie sans le savoir.

**Collisions de noms.** Les prototypes emploient des classes courtes (`.chip`, `.fig`, `.enonce`, `.verdict`,
`.tool`…) dont certaines existent dans le site : tout style d'activité est préfixé par `.activites-act`, et
`.activites-act .enonce` annule le style d'énoncé du site. Les identifiants (`#tab`, `#verdict`, `#b-next`…)
sont communs à plusieurs activités : une seule activité est montée à la fois.

### 118. Les trois premières activités, venues de prototypes de l'auteur (11 nov. 2026)

L'auteur a fourni trois pages autonomes : deux « explorables » (la dérivée en Première, la limite d'une suite
en Terminale) et un atelier de géométrie dynamique à dix défis. Consigne : reprendre la charte, la navigation
et la structure du site, garder tel quel le code JavaScript des figures et, pour l'atelier, le moteur de
vérification entre `//<engine>` et `//</engine>`.

**Ce qui a été gardé.** Le code de chaque prototype est recopié dans `monter()` entre deux repères (« début du
code du prototype », « fin »), sans réécriture ni remise en forme. Le HTML est repris section par section, avec
les mêmes identifiants. Ont disparu : les polices Google, la marge rouge de cahier, le grand titre, les notes
« prototype » et « site de recherche ».

**Ce qui a changé dans le code, avec l'accord de l'auteur.**
1. *Vouvoiement.* Le site vouvoie ; les prototypes tutoyaient, y compris dans des messages écrits dans le code
   (consignes et indices des défis de l'atelier, à l'intérieur du moteur ; verdicts ; aides des outils). Ces
   chaînes ont été passées au « vous », sans toucher à la logique.
2. *Limite d'une suite : comparaisons exactes.* Deux erreurs de même nature, trouvées en vérifiant.
   (a) Quand la limite proposée est fausse et que ε = |ℓ − L|, `rankFor` répondait « aucun rang » sans
   regarder : or pour (3n − 2)/(n + 1), ℓ = 2,5 et ε = 0,5 (valeur par défaut), tous les termes sont dans
   ]2 ; 3[ dès n = 5 ; le verdict « dès que ε ≤ 0,50… » était faux lui aussi (désormais « ε < »).
   (b) Le test « u_n dans la bande » calculait `Math.abs(u(n) - l) < e` en flottants : pour 2 + (−1)ⁿ/n, ℓ = 2,
   ε = 0,01, la machine trouve 2 + 1/100 − 2 < 0,01 et la page affichait N = 100 au lieu de 101 (de même 20 au
   lieu de 21 pour ε = 0,05, dans le tableau affiché à l'ouverture). Correction : ℓ et ε étant des décimaux à
   trois chiffres au plus, chaque suite porte une fonction `ins(n, l, e)` qui compare en millièmes entiers
   (exact pour les trois suites rationnelles ou géométrique et pour 2 + (−1)ⁿ ; la suite en sin n, dont aucun
   terme ne peut tomber sur un bord puisque sin n est transcendant, reste comparée en flottants), et un champ
   `side` (signe constant de u_n − L) qui tranche le cas ε = |ℓ − L|. `inBand` sert au calcul du rang, à la
   couleur des points et au jeu. Contrôle : 4 392 triplets (suite, ℓ, ε) comparés à l'arithmétique exacte de
   Python (`fractions`), zéro écart.

3. *Atelier : outil « Intersection »* (demande de l'auteur : avec l'outil Point, un seul des deux objets
   survolés était surligné, et l'on ne savait pas si le point serait bien l'intersection). Ajouts dans
   l'interface seulement, le moteur entre `//<engine>` et `//</engine>` restant identique au prototype hors
   chaînes de texte (contrôlé par comparaison) : `snapInter` (croisement à portée du pointeur), `addInter`,
   une branche de `click`, l'état `snap`. L'outil s'emploie de deux façons : cliquer sur un croisement crée ce
   point ; cliquer sur une ligne puis sur une autre crée tous leurs points communs (les deux pour deux cercles),
   ce qui convient au doigt, où il n'y a pas de survol. Avec les outils Point et Intersection, le survol d'un
   croisement surligne désormais les deux lignes et entoure en vert le point qui sera créé ; pour Point,
   l'aperçu emploie les mêmes seuils que `makePoint`, donc il montre exactement ce que le clic fera. Vérifié :
   triangle équilatéral construit avec l'outil et reconnu, à la souris (1280 px) et sur 360 px.

**Vérifications faites.** Construction sans erreur ; Playwright en clair et en sombre, à 1280 et à 360 px :
aucun débordement horizontal, aucune erreur de script (la seule erreur de console est la requête vers Google
Fonts, sans réseau dans l'environnement de travail). Atelier : un triangle équilatéral construit par deux
cercles est reconnu, le même placé à vue est refusé et le contre-exemple est rejoué. Après avoir quitté une
activité, plus aucun style ni abonnement ne reste.

**Points à connaître, non traités.**
- Les formules des activités sont en HTML simple (italiques, indices), pas en KaTeX : elles sont mêlées aux
  nombres que l'on fait glisser. Les textes des pages de lecture, eux, sont en LaTeX.
- « Vérifier » de l'atelier est un test sur quarante déplacements aléatoires, pas une démonstration ; le texte
  ajouté sous l'atelier le dit.
- Dérivée : le verdict « dérivable ou non » compare deux taux d'accroissement pour h = ±10⁻⁶ ; c'est exact pour
  les quatre fonctions proposées, ce ne serait pas une méthode générale.
- Les nombres surlignés se règlent au clavier (flèches) ; les points des figures (canvas) et la planche de
  l'atelier ne se manipulent qu'à la souris ou au doigt.
- L'atelier garde la liste des défis réussis dans `localStorage` (`atelier-construction-done`).
- Sous chaque activité, trois blocs rédigés ont été ajoutés : « Le piège le plus courant », « Où lire la
  démonstration » (chapitre de cours, fiches de l'édifice), « Ce que la page calcule ».

**Ajouter une activité.** Écrire `activites/<id>.js` sur le modèle des trois autres (importer `bac` et `css`
de `commun.js`) ; ajouter l'entrée dans `rubriques/activites.yaml` (avec `groupe: explorations` pour une
exploration, ou sans groupe pour un intercalaire à elle) ; construire ; regarder ;
entrée dans `rubriques/nouveautes.yaml`. Une première liste de dix idées (toile d'araignée des suites
récurrentes, sommes de Riemann, accroissements finis, polynômes de Taylor, méthode d'Euler, de Moivre-Laplace,
racines n-ièmes, argument diagonal, polynômes de Bernstein, phénomène de Gibbs) a été proposée à l'auteur, qui
décidera plus tard.

### 119. Pages de lecture et partage (11 nov. 2026)

`lecture-activites.mjs` (`pagesActivites(ctxLecture)`, appelé par `rendu.mjs` après les cours) écrit
`/activites/` (les activités par groupe, puis les autres) et `/activites/<id>/` : niveau, résumé, « Ce que l'on y fait » (champ
`texte` du catalogue : ce qu'on manipule, ce que cela signifie, le piège, avec des valeurs vérifiées), liens
vers `/cours/<id>/` et `/edifice/<nœud>/`, bouton « Ouvrir dans l'atlas ». Ces adresses entrent d'elles-mêmes
dans le plan du site (4 adresses). Le bouton « Partager » donne `/activites/<id>/` pour une activité et
`/activites/` sinon (ligne `activites` de `adressePartage`). « Signaler une erreur » : `aProposSignalBouton`
au pied de chaque activité.

### 120. Explorations écrites pour le site ; liste d'attente (11 nov. 2026)

**`activites/figures.js`.** Outils communs aux explorations qui ne viennent pas d'un prototype : `scene(racine,
rendre)` (couleurs du thème, rendu différé, suivi du thème et de la taille, `arreter()`), `toile`, `vue`,
`vueEgale`, `grille`, `courbe` (avec coupures aux discontinuités), `droite`, `etiquette`, `poignee`, `pastille`,
`glisser` (souris et doigt), nombres à la française (`fr`, `frc`), `fraction` exacte, styles `cssFigures`
(réglages par curseurs étiquetés, lectures) et `suite()` (piège, démonstration, ce que la page calcule). Les
fonctions de tracé reprennent celles des prototypes de l'auteur, pour un aspect identique. Règle suivie : tout
paramètre se règle par un curseur natif (donc au clavier), le glissement sur la figure venant en plus.

**Trois explorations publiées le 11 nov.**, une par couleur.
- `cercle-trigo` (Première, géométrie) : point sur le cercle, cos et sin lus comme coordonnées, courbes
  déroulées, angles associés avec la symétrie correspondante. Angle en douzièmes de π ; valeurs exactes tirées
  d'une table pour les multiples de π/6 et π/4, décimales à 10⁻⁴ sinon.
- `second-degre` (Première, algèbre) : coefficients par demi-unités, stockés en entiers doublés (A, B, K) ;
  Δ = (B² − 4AK)/4, α = −B/(2A), β = −(B² − 4AK)/(8A) calculés en entiers et écrits en fractions ; racines
  exactes si B² − 4AK est un carré parfait. Le curseur de *a* saute par-dessus 0. Lieu du sommet quand *b*
  varie : y = −ax² + c. Contrôles faits à la main sur quatre trinômes, dont −1,5x² + 2,5x + 2 (Δ = 18,25,
  S(5/6 ; 73/24)).
- `aire-primitive` (Terminale, analyse) : F(x) = G(x) − G(a) avec une primitive G exacte par fonction (dérivée
  de G comparée à f numériquement, écart < 10⁻⁹) ; rectangle de même aire que la tranche [x ; x + h] ; fonction
  en escalier pour montrer la nécessité de la continuité (taux 2,5 à droite, 1 à gauche en x = 1).

**Liste validée par l'auteur (« les vingt idées »), restant à écrire**, dans l'ordre proposé : toile d'araignée
des suites récurrentes ; suites arithmétiques et géométriques ; le nombre e ; l'intégrale par rectangles ;
valeurs intermédiaires et dichotomie ; méthode d'Euler ; accroissements finis ; développements limités ;
convexité ; produit scalaire ; multiplication complexe et racines n-ièmes ; droites et plans de l'espace ;
matrice 2×2 et déterminant ; racines et coefficients d'un polynôme ; algorithme d'Euclide en rectangles ;
binomiale et courbe en cloche ; loi des grands nombres. Demandes en attente du même message : des défis plus
difficiles dans l'atelier (figure codée à reproduire), des explorations de dénombrement et des casse-têtes.

### 121. Groupe « Casse-têtes » : taquin et tours de Hanoï (11 nov. 2026)

**Demande de l'auteur.** Une troisième sous-rubrique, à côté d'Explorations et de l'Atelier, pour les vrais
casse-têtes : on y joue d'abord, sur la page, avec des dimensions réglables dans la limite du jouable. N'y
entrent que des jeux ; les visualisations de dénombrement (chemins sur une grille, anniversaires, tiroirs…)
vont dans Explorations. Teinte propre au groupe : bleu pétrole `--activites-jeu` (#0e7490 en clair, #5cc8dc en
sombre), posée par `couleur: jeu` sur le groupe (attribut `data-teinte`), distincte du bleu de l'édifice et du
vert de l'analyse ; contraste 5,4:1 sur blanc.

**`activites/jeux.js`.** Styles communs (`.jeu`, plateau, ligne d'état, message). Les jeux sont faits de
boutons de la page et non de dessins : toute pièce se joue à la souris, au doigt et au clavier, et porte un
libellé pour les lecteurs d'écran.

**`taquin`.** Plateau de 2 à 5 lignes et colonnes. Mélange par une marche aléatoire de coups permis (donc
toujours soluble) ; bouton d'échange des pièces 1 et 2 pour produire une position insoluble. Invariant affiché :
signature de la permutation des cases (vide compris, par les cycles) × (−1)^d, d distance du vide au coin.
Jusqu'à 9 cases, parcours en largeur depuis la position rangée (Map code → distance), d'où le minimum restant
et le bouton « Un coup » ; au-delà, minorant par la somme des distances de Manhattan. Contrôle (Node) : pour
2×2, 2×3, 3×2, 2×4, 4×2 et 3×3, le nombre de positions accessibles vaut N!/2 (12, 360, 360, 20 160, 20 160,
181 440), toutes d'invariant +1, et le diamètre du 3×3 est 31, valeur connue. La réciproque générale (toute
position d'invariant +1 est soluble dès 2 lignes et 2 colonnes) est marquée « admis ici ». Source vérifiée :
W. W. Johnson et W. E. Story, « Notes on the “15” Puzzle », American Journal of Mathematics 2 (1879), 397-404.

**`hanoi`.** 3, 4 ou 5 tours, 1 à 8 disques. Parcours en largeur des p^n positions depuis la position finale
(au plus 390 625, environ un quart de seconde pour tous les réglages réunis) : minimum exact depuis le départ et
depuis la position courante, « Un coup », « Montrer une solution » (animation lancée par l'utilisateur,
arrêtable). Contrôle (Node) : 3 tours 1, 3, 7, …, 255 ; 4 tours 1, 3, 5, 9, 13, 17, 25, 33 ; 5 tours 1, 3, 5,
7, 11, 15, 19, 23. Le texte démontre T(n) = 2T(n−1) + 1 (stratégie, puis premier et dernier déplacement du
grand disque). Sources vérifiées : jeu d'Édouard Lucas (1883) ; Thierry Bousch, « La quatrième tour de
Hanoï », Bull. Belg. Math. Soc. Simon Stevin 21(5) (2014), 895-912 ; cinq tours et plus : question ouverte,
ce que le texte dit, les nombres affichés venant du parcours exhaustif et non de la conjecture.

**Casse-têtes envisagés ensuite** : jeu des inversions (« Lights Out », système linéaire sur le corps à deux
éléments, taille réglable), solitaire à pions (invariant de coloriage), grenouilles sauteuses, problème des
huit dames (taille réglable), pavage par dominos de l'échiquier écorné.

### 122. Atelier de construction : neuf défis de plus, dont cinq figures codées (11 nov. 2026)

Demande de l'auteur, avec son accord pour étendre le moteur (entre `//<engine>` et `//</engine>`) : des défis
plus difficiles, et des figures montrées avec leurs codages, à reproduire. Les ajouts sont insérés par
`CH.splice` juste avant la liste d'ordre, sans modifier le code existant du moteur ; l'atelier compte
dix-neuf défis et l'atelier libre.

**Constructions classiques** (même forme que les défis d'origine : `cands` tolérant, `strict` à 10⁻⁶) : centre
de gravité, symétrique d'un point par rapport à une droite (il n'y a pas d'outil symétrie), orthocentre, partage
d'or d'un segment (les deux points de partage sont acceptés ; l'indice donne la construction par le triangle
rectangle de côtés AB et AB/2, pour laquelle AD = AC − CB = (√5 − 1)/2 · AB).

**Figures codées** (`modele(id, titre, texte, indice, modèle, contraintes)`). Le modèle (points, segments,
pointillés, traits d'égalité, angles droits) est dessiné en SVG dans la fiche du défi par `modelSvg`, côté
interface. Les contraintes portent sur les rôles 0, 1, 2… du modèle : `eq` (longueurs égales), `perp`, `par`,
`mid` (milieu), chacune avec une tolérance relative à ses propres longueurs (`ctrOne`). `modCands` cherche par
retour arrière les points de l'élève qui peuvent tenir les rôles (contrainte testée dès que ses rôles sont tous
attribués ; au plus 24 candidats), `modStrict` exige toutes les contraintes à 10⁻⁶ et des points distincts.
Cinq figures : deux triangles équilatéraux accolés, triangle rectangle et milieu de l'hypoténuse, médiane
prolongée (parallélogramme), rectangle deux fois plus long que large, carré surmonté d'un triangle équilatéral.

**Contrôle** (`node`, moteur extrait du module) : pour chacun des neuf défis, une construction correcte est
reconnue (« ok ») et la même figure posée à vue, tous points libres, est refusée (« fragile »). Vérifié aussi
dans le navigateur sur une figure codée.

### 123. Retouches demandées et deux explorations de plus (11 nov. 2026, après-midi)

**Retouches demandées par l'auteur.**
- *Largeur du texte.* Le texte des activités était limité à 46rem (longueur de ligne de lecture) alors que les
  figures occupaient toute la page : l'auteur y a vu un défaut. `.activites-act .col` n'a plus de largeur
  maximale ; le texte remplit la page (1180 px au plus).
- *Curseurs plus fins.* Second degré : pas de 0,05 au lieu de 0,5 ; les coefficients sont stockés en vingtièmes
  entiers (A, B, K), Δ = (B² − 4AK)/400, α = −B/(2A), β = −(B² − 4AK)/(80A), toujours calculés en entiers.
  Affichage : fraction si le dénominateur réduit ne dépasse pas 20, sinon valeur approchée à 10⁻³ précédée de
  « ≈ » (fonction `rat`). Cercle trigonométrique : l'angle avance par degrés entiers (π/180) au lieu de π/12,
  et s'accroche au multiple de π/12 le plus proche, à deux degrés près, quand on relâche le point ; les valeurs
  exactes restent celles des multiples de π/6 et π/4.
- *Taquin.* La case vide est hachurée, bordée de tirets.
- *Hanoï.* Le socle de la tour de départ est orange avec la mention « départ » ; la tour d'arrivée est teintée
  en vert avec la mention « arrivée », et le message rappelle le but.
- *Atelier.* Son intercalaire prend la couleur de la géométrie (`couleur: geo`, violet `--c-geo`). L'auteur a
  écrit « l'orange de la géométrie » : dans le site, la géométrie est violette et l'orange est l'algèbre ; le
  violet a été retenu pour le sens, à confirmer.

**Deux explorations.**
- `toile-suite` (Terminale, Maths Sup ; analyse) : construction en toile d'araignée de u(n+1) = f(u(n)) pour
  a(x − 0,5) + 0,5, cos x et rx(1 − x). Points fixes par formule (0,5 ; 0 et 1 − 1/r) ou, pour le cosinus, par
  dichotomie (0,7391). Les verdicts n'affirment que ce qui est démontré : formule explicite pour l'affine,
  convergence globale pour le cosinus, critère local |f′(ℓ)| < 1 pour le reste.
- `binomiale` (Terminale, Maths Sup ; probabilités, première activité en bleu) : loi exacte calculée par les
  logarithmes, diagramme centré réduit (aires conservées), densité normale, tableau des probabilités à 1, 2, 3
  écarts-types. Valeurs contrôlées avec Python : n = 100, p = 0,5 → 0,7287 ; 0,9648 ; 0,9982 ; n = 30,
  p = 0,05 → 0,5975 ; 0,9392 ; 0,9967 ; n = 50, p = 0,3 → 0,7204 ; 0,9567 ; 0,9969. Le piège retenu est la
  correction de continuité (0,7287 contre 0,6827).

Restent quinze idées de la liste des vingt, les visualisations de dénombrement et d'autres casse-têtes.
- *Atelier, fiche de gauche.* Sur ordinateur (au-delà de 900 px), la fiche a exactement la hauteur de la planche
  (`height: 0; min-height: 100%` dans une grille étirée) : la liste des défis prend toute la place restante,
  ses lignes sont resserrées et la planche monte jusqu'à 76 % de la hauteur de la fenêtre (820 px au plus). Sur
  un écran de 1080 px, presque toute la liste est visible sans défiler. Sur téléphone, rien ne change.
- *Taquin au clavier.* Les flèches n'agissaient que si une pièce avait le focus, et le perdaient dès qu'une pièce
  devenait la case vide (bouton désactivé) : l'auteur a constaté qu'elles ne poussaient rien. Elles sont
  maintenant écoutées sur la fenêtre (doublure de `bac()`, donc retirées en quittant l'activité), seulement quand
  le plateau est à l'écran et hors des champs, listes et curseurs ; la case vide n'est plus un bouton désactivé.
- *Vignettes.* Chaque carte d'activité porte un petit dessin au trait (champ `vignette` du catalogue : intérieur
  d'un SVG de 120 × 72, classes `a` trait coloré, `f` aplat, `p` point, `t` tirets, `e` trait fort), à la couleur
  de la carte. Toute nouvelle activité doit avoir la sienne.
- *Atelier, titres des groupes de défis.* En violet (`--c-geo`), gras, soulignés d'un filet, à la demande de
  l'auteur, pour se repérer dans la liste.

### 124. Produit scalaire, chemins sur une grille, « Tout éteindre » ; hauteur des figures (11 nov. 2026)

**Décisions de l'auteur.** L'intercalaire de l'atelier reste violet (confirmé). Les activités continuent dans
l'ordre proposé. L'entrée des Nouveautés porte désormais la rubrique `activites`, acceptée par `construire.py`
depuis un commit de la conversation À propos ; les ajouts du jour sont dans une seconde entrée.

**Hauteur des figures.** L'auteur a signalé que, dans « La pente en un point », les figures superposées
(courbe et trace de la dérivée, courbe mystère et zone de dessin) dépassaient la hauteur de l'écran. Règle
désormais commune (`commun.js`) : une figure seule est limitée à 70 % de la hauteur de la fenêtre, et deux
figures qui se lisent ensemble (classe `paire`, ou les toiles `cv3t`, `cv3b`, `cv4t`, `cv4b` du prototype) ont
chacune 31 % de cette hauteur (entre 150 et 330 px), si bien que la paire tient dans la fenêtre. Aucun code de
figure n'a changé : chaque figure lit la taille réelle de sa toile.

**`produit-scalaire`** (Première, géométrie). Deux vecteurs d'origine O, extrémités déplaçables ou réglées par
quatre curseurs (demi-unités), projeté H de B sur (OA). Trois calculs affichés : coordonnées (exact),
longueurs et angle, OA × OH signé. Contrôlé : (4 ; 1)·(1,5 ; 3) = 9 ; (3 ; 2)·(−2 ; 3) = 0 ; (4 ; 0)·(−2,5 ; 2)
= −10.

**`chemins-grille`** (Terminale, Maths Sup ; nouveau domaine « Dénombrement », en bleu). Grille de n sur p pas
(1 à 8), chemin tracé par boutons, mot du chemin, nombre de chemins en chaque nœud par additions (entiers
exacts, au plus 12 870), relation de Pascal lue sur le nœud choisi. « Au hasard » tire un chemin uniformément.

**`inversions`**, titre « Tout éteindre » (casse-tête ; Maths Sup). Plateau de 2 à 7 lignes et colonnes. La
matrice A (N × N sur F2) est réduite une fois par taille par le pivot de Gauss appliqué à [A | I] ; on en tire
le rang, une base du noyau, puis pour chaque position une solution particulière et la plus courte des 2^k
solutions (k ≤ 4 ici). Contrôles (Node) : dimensions du noyau pour toutes les tailles (3×3 : 0 ; 4×4 : 4 ;
5×5 : 2, rang 23 ; 7×7 : 0…), « tout allumé » soluble pour toutes ; sur 1 440 positions aléatoires, la solution
rendue éteint toujours la position et, pour les plateaux de 12 cases au plus, sa longueur est le minimum trouvé
par recherche exhaustive ; 5×5 tout allumé : 15 appuis.

Explorations : neuf. Casse-têtes : trois. Restent de la liste des vingt : suites arithmétiques et géométriques,
nombre e, intégrale par rectangles, dichotomie, méthode d'Euler, accroissements finis, développements limités,
convexité, multiplication complexe, droites et plans de l'espace, matrice 2×2, racines et coefficients, Euclide
en rectangles, loi des grands nombres ; puis anagrammes, anniversaires, tiroirs, dérangements, Catalan.

### 125. Règle des curseurs fluides ; Euler, nombres complexes, problème des dames (11 nov. 2026)

**RÈGLE DE L'AUTEUR POUR TOUTE VISUALISATION, PRÉSENTE OU FUTURE.** Un curseur ou un point déplaçable ne doit pas
avancer par sauts visibles : le pas est petit (0,05 ou 0,01 pour une grandeur réelle, un degré pour un angle),
de sorte que la figure bouge de façon continue. Pour retrouver facilement les valeurs rondes, un point que l'on
déplace sur la figure s'aimante légèrement sur les nœuds du quadrillage (ou sur les valeurs remarquables), sans
que le curseur lui-même soit grossier. Seules les grandeurs entières par nature (nombre de pas, n d'une loi
binomiale, taille d'un plateau) avancent par unités. L'exactitude reste due : on stocke les valeurs en entiers
(vingtièmes, centièmes, degrés) et l'on calcule sur ces entiers. Appliqué le 11 nov. au second degré (0,05), au
cercle trigonométrique (degré), au produit scalaire (0,05, aimant à 0,13 des entiers, produit calculé en
vingtièmes), à la borne a de l'aire (0,05), à p de la binomiale (0,01), à k d'Euler (0,05).

**Figures basses.** Les figures superposées, limitées en hauteur au §124, étaient étirées sur toute la largeur
de la page, donc aplaties : l'auteur ne lisait plus les variations. Leur cadre est maintenant rétréci à 2,1
fois la hauteur d'une figure et centré (`.fig:has(canvas.paire, #cv3t, #cv4t)`).

**`euler`** (Terminale, Maths Sup ; analyse). y′ = ky, y(0) = 1 sur [0 ; 2], N pas : valeurs (1 + kh)^n et
solution e^{kx}, toutes deux en forme close. Tableau des écarts pour N = 10 à 160 et leurs rapports (1,81 ;
1,90 ; 1,94 ; 1,97 pour k = 1). Verdict selon le facteur 1 + kh (instabilité si h > 2/|k|). Contrôlé : k = 1 →
6,1917 ; 6,7275 ; 7,0400 pour N = 10, 20, 40 ; e² ≈ 7,3891.

**`complexes`** (Maths expertes, Maths Sup ; géométrie). z et w par module (pas de 0,05) et argument (degré) ;
zw calculé par la formule algébrique, puis module et argument lus sur le résultat, pour constater la règle.
Triangles semblables (0, 1, z) et (0, w, zw) ; puissances de z ; boutons des racines n-ièmes de l'unité.

**`dames`** (casse-tête ; n de 4 à 10). Toutes les solutions par retour arrière, familles sous les huit
symétries du carré. Contrôlé (Node) contre les valeurs connues : 2, 10, 4, 40, 92, 352, 724 solutions et
1, 2, 1, 6, 12, 46, 92 familles. Le piège cité est vérifié : sur 8 × 8, les dames en (1, 1) et (2, 3) ne se
menacent pas et n'appartiennent ensemble à aucune solution.

Explorations : onze. Casse-têtes : quatre.

**Clavier (règle).** Quand un texte annonce des touches fléchées, elles doivent agir sans clic préalable : on les
écoute sur la fenêtre par la doublure de `bac()` (retirée en quittant l'activité), seulement quand la figure est
à l'écran et hors des champs, listes et curseurs. Fait pour le taquin et, à la demande de l'auteur qui s'y
attendait, pour les chemins sur une grille (→, ↑, et ← pour retirer un pas).

**Atelier : liaisons visibles (demande de l'auteur).** Avec un outil de tracé, le point survolé (celui par
lequel le cercle ou la ligne va passer) et le premier point déjà choisi portent un anneau vert ; l'aperçu en
pointillés s'accroche à ce point et passe au vert ; une ligne survolée, à laquelle un point va s'attacher, est
doublée d'un trait vert. La ligne d'aide annonce la liaison (« Le cercle passera par le point B : cliquez pour
le relier », point accroché à une ligne, point d'intersection). Ajouts dans l'interface seulement.

**Descriptions de la rubrique (demande de l'auteur).** Elles dataient de l'ouverture, quand il n'y avait que des
explorations. Menu : « Explorations interactives, casse-têtes à résoudre et atelier de géométrie. » Carte de
l'accueil et introduction de la page (titre « Explorer, jouer, construire ») : les trois familles sont nommées.

### 126. Dichotomie, matrice, Euclide ; retouches des casse-têtes (11 nov. 2026)

**`dichotomie`** (Terminale, Maths Sup ; analyse). Quatre équations : x³ − 2x − 5 = 0 sur [2 ; 3], cos x = x sur
[0 ; 1], x² = 2 sur [1 ; 2], et le piège 1/(x − 1,3) sur [1 ; 2], qui change de signe sans s'annuler. Jusqu'à
trente étapes ; les bornes sont des dyadiques exacts en machine. Option « cadrer sur l'intervalle courant ».
Contrôlé : 2,0945515 ; 0,7390851 ; 1,4142136.

**`matrice`** (Maths expertes, Maths Sup ; algèbre). Coefficients de −2,5 à 2,5 par pas de 0,05, traités en
vingtièmes entiers : déterminant et discriminant (a − d)² + 4bc exacts, d'où les cas « déterminant nul » et
« valeur propre double » sans arrondi. Extrémités des colonnes déplaçables, aimantées aux demi-entiers. Carré
unité et lettre F (pour voir le retournement), directions propres sur demande. Contrôlé : (1,5 ; 0,5 ; 0,5 ; 1)
→ dét 1,25, valeurs propres 0,691 et 1,809.

**`euclide`** (Maths expertes, Maths Sup ; algèbre). a, b entiers de 1 à 120 ; carrés d'une couleur par étape,
divisions successives, PGCD, nombre de carrés, fraction continue. Contrôlé : 45 et 12 → quotients 3, 1, 3,
PGCD 3 ; 89 et 55 → neuf divisions (huit quotients 1 puis 2) ; 120 et 7 → 17, 7.

**Dames (demande de l'auteur).** Les cases menacées sont teintées en bleu (couleur du jeu) et non plus en orange.
La page ne dit plus qu'une position sans menace ne peut plus être complétée : elle laisse chercher, et n'annonce
l'impasse que lorsque toutes les cases sont occupées ou menacées. Le bouton « Une dame de plus » le dit s'il
est sollicité sans issue.

**Tout éteindre (demande de l'auteur).** Bouton « Revenir au départ » : rétablit la position d'avant le premier
appui et remet le compteur à zéro. Le minimum d'appuis depuis la position de départ est calculé à sa création et
rappelé en fin de partie (« en 34 appuis ; le minimum était de 5 »), pour que le joueur compare. Règle à suivre pour les prochains casse-têtes : toujours offrir de reprendre
la même position, en plus d'en tirer une nouvelle.

**Atelier : outil « Estomper » (demande de l'auteur).** Quand les traits de construction s'accumulent (cercle
circonscrit : six cercles et trois droites), la figure devient illisible. L'outil, placé avant « Trace », atténue
le trait cliqué (droite, segment ou cercle, donné ou construit) à 16 % d'opacité, et le rétablit au second clic.
Le trait reste un objet à part entière : il retrouve de la présence au survol, on peut y accrocher un point ou
en prendre l'intersection, et la vérification l'ignore (champ `dim` de l'objet, lu seulement par le dessin).
Ajout dans l'interface, hors du moteur. La barre d'outils a été resserrée pour tenir sur une ligne à 1280 px.
`atelier.js` est désormais modifié directement : `/tmp/gen/gen.py` n'est plus la source.

Explorations : quatorze. Casse-têtes : quatre.

### 127. Suites, nombre e, intégrale par les rectangles (11 nov. 2026, soir)

**`suites`** (Première, Terminale ; analyse). u₀ et r (pas de 0,05), v₀, q (pas de 0,01), rang de 2 à 40. Termes
et somme de la suite arithmétique en entiers (centièmes) ; sommes calculées par la formule et recoupées par
addition (un « ? » s'afficherait en cas de désaccord). Rang à partir duquel la géométrique dépasse l'autre pour
toujours : premier rang où vₙ > uₙ et vₙ(q − 1) ≥ r (l'écart ne fait ensuite que croître). Contrôlé : 5 + 3n
contre 0,5 × 1,2ⁿ → rang 29 ; v₂₀ ≈ 19,17 ; v₄₀ ≈ 734,9.

**`nombre-e`** (Première, Terminale ; analyse). Base a de 1,2 à 4,5 (pas de 0,001), tangente en 0 de pente ln a,
droite repère y = x + 1. Puis (1 + 1/n)ⁿ pour n = 10⁰ à 10⁶ et la somme des 1/k! jusqu'à m = 17. Limites
choisies pour que les flottants ne faussent rien : à n = 10⁸, l'arrondi de 1 + 1/n donne un écart de 3,0 × 10⁻⁸
au lieu de 1,36 × 10⁻⁸ ; on s'arrête donc à 10⁶. Contrôlé : 2,5937 ; 2,7048 ; 2,7169 ; m = 9 → 2,7182815.

**`rectangles`** (Terminale, Maths Sup ; analyse). x² sur [0 ; 1], 1/x sur [1 ; 2], sin sur [0 ; π], √x sur
[0 ; 1] ; rectangles à gauche, à droite, au milieu, trapèzes ; n de 1 à 200 ; tableau des erreurs pour n = 10 à
160 et rapports. Contrôlé : x², n = 10 → 0,285 ; 0,385 ; 0,3325 ; 0,335 ; rapports 2 (gauche) et 4 (milieu,
trapèzes) ; √x au milieu → 2,73 à 2,80 ; sin : sommes à gauche et à droite égales.

Explorations : dix-sept. Casse-têtes : quatre. Restent de la liste des vingt : accroissements finis,
développements limités, convexité, droites et plans de l'espace, racines et coefficients d'un polynôme, loi des
grands nombres ; puis anagrammes, anniversaires, tiroirs, dérangements, Catalan ; casse-têtes : solitaire,
grenouilles, dominos sur l'échiquier écorné.

### 128. Polynômes de Taylor, loi des grands nombres, anniversaires (11 nov. 2026, soir)

**`taylor`** (Maths Sup ; analyse). Sept fonctions (sin, cos, exp, ln(1 + x), 1/(1 − x), √(1 + x), et
exp(−1/x²) prolongée par 0), ordre 0 à 15, point x déplaçable. Coefficients en forme close, évaluation par
Horner ; le polynôme est écrit avec des coefficients rationnels retrouvés par fractions continues (5x⁴/128,
x⁷/5040). Bande verte ]−1 ; 1[ pour les trois fonctions de rayon 1. Les verdicts sur la convergence en un point
fixé énoncent des faits connus (rayon de convergence, cas du bord) : ils ne sont pas démontrés dans la page.
Contrôlé : ln(1 + x) en 1,5 → ordre 2 : 0,375 ; ordre 10 : −2,4031 ; exact 0,9163.

**`grands-nombres`** (Terminale, Maths Sup ; probabilités). Épreuves de Bernoulli ajoutées par paquets (aucune
animation), jusqu'à 100 000 ; fréquence sur échelle logarithmique, zone p ± 2σ/√n, six séries précédentes en
gris. Les séries sont des simulations (dit dans la page) ; la zone et les bornes de Bienaymé-Tchebychev sont
calculées. Contrôlé : p = 0,5 → n ≥ 2 000 (δ = 0,05) et n ≥ 50 000 (δ = 0,01) pour 95 %.

**`anniversaires`** (Terminale, Maths Sup ; dénombrement). d = 365, 12 ou 7 ; probabilité exacte par le produit
des 1 − k/d, comparée à 1 − (1 − 1/d)ⁿ (« le même jour que moi ») ; tirage d'un groupe (dates affichées,
coïncidences en orange) ou de 1 000 groupes. Contrôlé : P(22) = 0,4757 ; P(23) = 0,5073 ; P(50) = 0,9704 ;
P(57) = 0,9901 ; 1 − (364/365)²³ = 0,0612 ; seuil de l'autre question : 253 personnes (0,5005 contre 0,4991 pour
252) ; 12 mois → 5 personnes ; 7 jours → 4.

Explorations : vingt. Casse-têtes : quatre. Restent de la liste des vingt : accroissements finis, convexité,
droites et plans de l'espace, racines et coefficients d'un polynôme ; dénombrement : anagrammes, dérangements,
Catalan ; casse-têtes : solitaire, grenouilles, dominos sur l'échiquier écorné.

### 129. Formules en LaTeX ; accroissements finis, convexité, grenouilles (11 nov. 2026, soir)

**Formules composées par KaTeX (demande de l'auteur, qui trouvait la formule de P(n) peu lisible).** Le site
compose de lui-même tout `<span class="kx">…</span>` (en ligne) ou `<span class="kx kxd">…</span>` (hors texte)
inséré dans la page (`composerFormule`, observateur du gabarit) : il suffit donc d'écrire le LaTeX dans le HTML
du module, sans rien ajouter au gabarit. Attention : le HTML est une chaîne JavaScript, chaque barre oblique
inverse doit y être doublée (`\\frac`). RÈGLE désormais : les énoncés encadrés (`.def`) et toute formule à
fraction, somme ou produit sont en LaTeX ; les lettres isolées mêlées aux nombres réglables restent en HTML.
L'encadré est alors un `<div class="def">` (paragraphes et formules hors texte) ; `commun.js` y rétablit la
graisse normale, réduit les formules hors texte sur téléphone (0,7 em) et les laisse défiler si elles débordent.
Les formules longues sont coupées en deux lignes (`aligned`). Converti : anniversaires, suites, Taylor, grands
nombres, rectangles, nombre e, accroissements, convexité, dichotomie, Euclide, matrice. Restent en HTML simple :
les explorations antérieures (§120 à §125) et les prototypes ; à convertir au fil des retouches.
Les lectures (`.lectures`) ne coupent plus un nombre en deux lignes : c'est le libellé qui passe à la ligne.

**`accroissements`** (Maths Sup ; analyse). x³ − 3x, x², sin x, |x| ; A et B déplaçables (pas de 0,05, aimant aux
demi-entiers) ; tous les c de ]a ; b[ tels que f′(c) égale la pente de la corde (changements de signe sur 2 000
points, puis dichotomie). Contrôlé : x³ − 3x sur [−2 ; 2] → pente 1, c = ±1,155 ; x² → milieu ; |x| sur
[−1 ; 2] → aucun.

**`convexite`** (Terminale, Maths Sup ; analyse). exp, x², ln, x³ − 3x, x⁴, sin ; corde [AB] et tangente en T.
Position par rapport à la corde décidée par le signe de f″ (points de changement connus exactement) ; position
par rapport à la tangente contrôlée sur 600 points. Erreur trouvée en vérifiant : le signe initial de f″ pour le
sinus était inversé (la page annonçait « convexe » sur [0,5 ; 2,5]) ; corrigé avant publication.

**`grenouilles`** (casse-tête ; 1 à 6 par couleur). Parcours exhaustif des positions accessibles : impasses,
nombre de solutions, coup conseillé. Démonstration par double comptage : toute solution a nm sauts et n + m pas.
Contrôlé (Node) : 72 positions et 13 impasses pour 3 et 3 ; 476 positions pour 5 et 5, 1 089 pour 6 et 6 ;
exactement deux solutions dès que n ≥ 2 et m ≥ 2 (une par couleur du premier coup) ; avec une seule grenouille
d'un côté, il y en a davantage (3, 5, 8, 13, 21 pour 2 à 6 en face). Comme pour les dames, la page n'annonce
l'impasse que lorsque plus rien ne bouge ; « Annuler un coup » et « Recommencer » sont offerts.

Explorations : vingt-deux. Casse-têtes : cinq. Restent de la liste des vingt : droites et plans de l'espace,
racines et coefficients d'un polynôme ; dénombrement : anagrammes, dérangements, Catalan ; casse-têtes :
solitaire, dominos sur l'échiquier écorné.

### 130. Dominos, chapeaux mélangés, racines et coefficients (11 nov. 2026, soir)

**`dominos`** (casse-tête ; 2 à 8 lignes et colonnes). Plateau entier, privé de deux coins opposés (de même
couleur ; si les dimensions leur donnent des couleurs différentes, on retire un coin voisin), ou de deux cases
tirées au hasard, de couleurs différentes ou non. Pose par deux clics, retrait par un clic. Compteurs des cases
libres claires et foncées (l'invariant). « Est-ce possible ? » : décompte des couleurs, puis couplage parfait
par chemins augmentants ; « Un domino » : une paire du couplage. Nombre de pavages du plateau entier par profils
(contrôlé : 2×3 → 3 ; 3×4 → 11 ; 4×4 → 36 ; 2×8 → 34 ; 6×6 → 6 728 ; 8×8 → 12 988 816 = 3 604²). Théorème de
Gomory « admis ici », avec l'idée du circuit. Sources vérifiées (recherche web) : Kasteleyn, et Temperley et
Fisher, 1961 ; problème attribué à Max Black (1946), popularisé par Martin Gardner. Les deux gris des cases sont
fixes (non pris au thème) pour que « claire » et « foncée » gardent leur sens en mode sombre.

**`derangements`**, titre « Les chapeaux mélangés » (Terminale, Maths Sup ; dénombrement). n de 2 à 12 ; cartes
à échanger, points fixes en orange ; 10 000 mélanges (Fisher-Yates) ; tableau n!, Dₙ, Dₙ/n!. La récurrence
Dₙ = (n − 1)(Dₙ₋₁ + Dₙ₋₂) est démontrée dans la page ; la formule close est annoncée comme s'en déduisant, calcul
non détaillé (dit dans la page). Contrôlé : récurrence et formule close coïncident pour n ≤ 12 ; D₆/6! = 0,3681.

**`racines`** (Première, Maths Sup ; algèbre). Polynôme unitaire de degré 2 ou 3 à racines réelles déplaçables
(vingtièmes entiers, coefficients exacts) ; seconde figure : deux nombres de somme S et de produit P.
Contrôlé : racines −2, 1, 3 → x³ − 2x² − 5x + 6 ; S = 5, P = 6 → 2 et 3 ; S = 2, P = 2 → aucun.

**Écriture des formules dans un module écrit à la main.** Fonctions locales `K(t)` et `KD(t)` qui rendent
`<span class="kx">` et `<span class="kx kxd">` ; dans `${K('…')}`, une commande LaTeX s'écrit avec DEUX barres
obliques inverses (chaîne JavaScript ordinaire), et non quatre.

Explorations : vingt-quatre. Casse-têtes : six. Restent : droites et plans de l'espace ; anagrammes, nombres de
Catalan ; solitaire.

### 131. Nombres de Catalan ; encadrés des activités antérieures en LaTeX (11 nov. 2026, soir)

**`catalan`** (Terminale, Maths Sup ; dénombrement). n de 1 à 8 ; chemin tracé par boutons ou par les flèches
↑ ↓ ← (écoutées sur la fenêtre, règle du §125) ; mot de parenthèses ; galerie de tous les chemins de Dyck
jusqu'à n = 4 ; option « autoriser à passer sous 0 », qui dessine le symétrique par rapport au niveau −1 à
partir du premier contact (principe de réflexion, démontré dans la page) ; récurrence par le premier retour.
Tirage uniforme pas à pas, par le nombre de fins possibles C(r, u) − C(r, u − 1) (contrôlé contre l'énumération
pour r ≤ 12). Contrôlé : 1, 2, 5, 14, 42, 132, 429, 1 430 par la récurrence et par les deux formules.

**Encadrés en LaTeX.** Les énoncés encadrés du second degré, de l'aire sous la courbe, de la toile d'araignée,
de la binomiale, des chemins sur une grille, des complexes, du taquin, de Hanoï, de « Tout éteindre », des dames
et des grenouilles sont maintenant composés par KaTeX (règle du §129) ; formules coupées en deux lignes quand
elles débordaient à 360 px. Restent en HTML simple : le texte courant de ces activités et les trois prototypes
(dérivée, limite d'une suite, atelier).

Explorations : vingt-cinq. Casse-têtes : six. Restent : droites et plans de l'espace ; anagrammes ; solitaire.

### 132. Retouches demandées : complexes et cercle trigonométrique (11 nov. 2026, soir)

**Complexes.** (1) Case « afficher w et le produit zw » : décochée, w, zw, leur triangle, leurs curseurs et
leurs lignes du tableau disparaissent, et la fenêtre se resserre (±2,5 au lieu de ±4,2). Les boutons des racines
de l'unité la décochent. (2) Erreur signalée par l'auteur : pour n = 3, on lisait z⁴ et z⁵ sur le triangle. La
page traçait toujours 24 puissances et les étiquetait de z² à z⁶ ; sur un cycle de longueur 3, z⁴ et z⁵
recouvraient z et z². Désormais, si |z| = 1 et si l'argument est un nombre entier de degrés, la période
360/pgcd(360, |arg|) est calculée et le tracé s'arrête au retour en 1, étiqueté « zⁿ = 1 » ; tous les sommets
portent leur nom, placé vers l'extérieur du cercle. Les puissances sont calculées directement
(|z|^k, k·arg réduit modulo 360 en entiers), sans produit itéré.

**Cercle trigonométrique.** L'auteur ne voyait pas la sinusoïde bouger avec le point : les courbes étaient dans
une seconde figure, plus bas, séparée par un paragraphe. Le cercle et les courbes sont maintenant dans la même
figure, côte à côte, à la même échelle verticale (pixels par unité calculés sur le cercle et repris par les
courbes) : un trait pointillé horizontal relie M au point de la sinusoïde. Le curseur et les lectures (en
ligne) sont sous l'ensemble ; la figure fait moins de 500 px de haut sur ordinateur. Sur téléphone, cercle puis
courbes sont empilés dans le même cadre, sans le trait de report. RÈGLE retenue : deux vues d'un même réglage
doivent tenir ensemble à l'écran, dans un seul cadre.

### 133. Solitaire et anagrammes (11 nov. 2026, soir)

**`solitaire`** (casse-tête). Plateau anglais (33 trous) ou français (37), trou de départ au choix. Pion à un
seul saut possible : il saute au clic ; sinon on choisit l'arrivée. Coloriage en trois couleurs selon
(ligne + colonne) mod 3, compteurs par couleur ; arrivées permises du dernier pion calculées avec les deux
coloriages diagonaux. Contrôlé (Node) : anglais, centre vide → 5 arrivées (centre et milieux des bords) ;
français, centre vide → aucune (12, 12, 12) ; français, trou voisin du centre → 4. « Un coup » : recherche en
profondeur avec mémoire des positions sans issue, bornée à 400 000 positions, trois réponses distinctes (coup
trouvé, aucune suite, recherche non aboutie) ; si l'invariant interdit déjà la victoire, elle n'est pas lancée.
Depuis le départ anglais : solution en 31 coups après environ 1 000 positions (une trentaine de millisecondes).
L'atteinte des cinq arrivées est justifiée dans la page (dernier saut fait dans l'autre sens) ; l'existence
d'une solution centrale est constatée par la recherche.

**`anagrammes`** (Terminale, Maths Sup ; dénombrement). Mot saisi (12 lettres au plus, accents retirés),
décompte des lettres, n!/(m₁!…m_k!) en entiers, liste sans doublon (complète jusqu'à 360 mots, sinon les 120
premiers). Seconde figure : pour un mot de 3 ou 4 lettres, les n! rangements numérotés rangés par mot obtenu
(principe des bergers). Contrôlé : MATHS 120 ; ANANAS 60 ; ELEVE 20 ; BANANE 180 ; AABBB 10 ; MISSISSIPPI
34 650 ; OTTO : 6 cases de 4.

Explorations : vingt-six. Casse-têtes : sept. Reste de la liste : droites et plans de l'espace. La liste
d'origine est donc épuisée à une idée près ; idées en réserve : polynômes de Bernstein, phénomène de Gibbs,
argument diagonal, marche aléatoire, théorème de Thalès et homothéties, lieux géométriques (pour l'atelier).

### 134. Espace ; texte courant en LaTeX ; couleurs du solitaire (11 nov. 2026, soir)

**`espace`**, « Droites et plans de l'espace » (Terminale ; géométrie). Plan ax + by + cz + d = 0 et droite
(A, u) ; coefficients par pas de 0,05, traités en vingtièmes entiers (n·u et n·A + d exacts, donc « parallèle »
et « contenue » sans arrondi) ; trois points A au choix, quatre exemples. Vue en projection orthogonale, que
l'on tourne en faisant glisser la figure ou par deux curseurs (azimut, hauteur) ; carré du plan centré sur le
projeté de l'origine ; partie de la droite située de l'autre côté du plan en pointillés ; vecteur normal posé
dans un coin du carré ; point I, projeté H, distance. Contrôlé : plan x + y + 2z − 4 = 0, A(1 ; 2 ; 3),
u(0 ; −0,5 ; −1) → n·u = −2,5, I(1 ; 1 ; 1), distance 5/√6 ≈ 2,041. La liste des vingt idées est épuisée.

**Texte courant en LaTeX (demande de l'auteur).** Outil `/tmp/conv/conv.py` (non versionné : un script de
passage unique) : dans le HTML statique d'un module, il repère les suites de lettres en italique, d'indices,
d'exposants, de nombres et de signes, les traduit en LaTeX et les enveloppe dans `<span class=kx>`. Il ne touche
ni aux libellés des curseurs, ni aux lectures, ni aux titres de tableaux, ni au code. Chaque traduction a été
relue dans son journal (environ 370 formules). Appliqué à : dérivée, limite d'une suite (prototypes), cercle
trigonométrique, second degré, aire, toile d'araignée, binomiale, produit scalaire, chemins sur une grille,
Euler, complexes, taquin, Hanoï, Tout éteindre, dames. Laissés tels quels : les titres de revues en italique,
deux fragments à parenthèses non fermées, les libellés des réglages, les textes écrits par le code (verdicts,
tableaux) et l'atelier, qui ne contient pas de formules. Contrôle : aucune formule en erreur ni en attente sur
les quinze pages, à 1280 et à 360 px.

**Solitaire : couleurs lisibles (demande de l'auteur).** Les trois teintes pâles derrière des pions tous bleu
pétrole ne se distinguaient pas. Quand le coloriage est affiché, chaque pion prend maintenant la couleur de son
trou (bleu, orange, vert, pleines), le trou vide en garde le contour, et la ligne des compteurs porte une
pastille et le nom de chaque couleur.

Explorations : vingt-sept. Casse-têtes : sept. Idées en réserve : polynômes de Bernstein, phénomène de Gibbs,
argument diagonal, marche aléatoire, Thalès et homothéties. L'auteur a annoncé deux idées à décrire en détail.

### 135. Deux prototypes de casse-têtes, NON PUBLIÉS : sudoku et polyominos (11 nov. 2026, soir)

L'auteur a demandé deux prototypes à discuter avant toute publication. Ils ne sont ni dans `activites/` ni dans
le catalogue. Leurs sources sont dans le projet (documents `claude/prototype-sudoku.js` et
`claude/prototype-polyominos.js`) ; pour les essayer, les copier dans `activites/` sous les noms `sudoku.js` et
`polyominos.js`, ajouter deux entrées au catalogue (groupe `casse-tetes`), construire. Une page autonome de
chacun a été remise à l'auteur (page du site où le module est inséré en ligne au lieu d'être importé).

**Sudoku.** Demande : générateur, difficulté réglable, résolution possible jusqu'au bout ; n'afficher une erreur
que si deux chiffres se gênent directement, jamais si la grille est devenue impossible ; variante où l'on pose
ses propres chiffres et où la grille est engendrée autour d'eux ; exposé mathématique. Prototype : tailles 4 × 4,
6 × 6, 9 × 9 ; moteur générique (blocs br × bc) ; solution tirée par retour arrière, indices retirés tant que la
solution reste unique et que le résolveur par déductions reste dans le niveau visé ; cinq niveaux définis par la
déduction la plus fine nécessaire (1 : place unique dans une zone ; 2 : chiffre unique dans une case ; 3 :
candidats confinés, paires ; 4 : triplets, X-wing ; 5 : au-delà) ; « Un pas » expliqué, « Résoudre jusqu'au
bout » ; notes ; clavier. Contrôlé (Node) : 288 grilles de 4 × 4 ; pour 9 × 9, les cinq niveaux sont atteints
exactement, grilles à solution unique, 10 à 600 ms par grille ; les petites tailles ne dépassent guère le
niveau 1 à 3. Sources vérifiées (recherche web) : 6 670 903 752 021 072 936 960 grilles (Felgenhauer et Jarvis,
2005), 5 472 730 538 essentiellement différentes (Russell et Jarvis, 2006), minimum de 17 indices (McGuire,
Tugemann, Civario, 2012). Proposition démontrée dans la page : unicité ⇒ au moins n − 1 chiffres distincts
parmi les indices.

**Polyominos.** Demande : générateur de formes quadrillées, du rectangle aux formes non simplement connexes, à
paver avec un type de pièce, toutes les pièces d'une taille, ou une liste établie ; exposé mathématique.
Prototype : pièces libres énumérées par croissance (1, 1, 2, 5, 12, 35, 108, contrôlé) ; trois familles de
défis (onze types seuls ; trominos, tétrominos, pentominos à volonté ; listes : cinq tétrominos, deux jeux,
douze pentominos, six pentominos au hasard) ; formes : rectangle, rectangle troué, escalier, croix, forme au
hasard par assemblage ; case « garantir une solution » (la page pave avant de proposer, sinon construit une
forme par assemblage et dit pourquoi) ; pose par clic avec aperçu au survol, rotation et retournement (R, F) ;
« Une pièce », « Est-ce possible ? » par recherche de couverture exacte bornée. Contrôlé (Node) : cinq
tétrominos sur 4 × 5 : aucun pavage ; T sur 6 × 6 : aucun ; L sur 8 × 8 privé d'une case : 21 pièces ;
pentominos sur 6 × 10 et sur 8 × 8 troué : pavage trouvé (1,7 s et 0,15 s) ; 3 × 20 : hors de la limite de
recherche. Sources vérifiées : 2 339, 1 010, 368 et 2 pavages des rectangles par les douze pentominos, 65 pour
le carré troué (Dana Scott, 1958) ; 6 × 10 résolu en 1960 par C. B. et J. Haselgrove ; Golomb, à partir de 1953.

Points soumis à l'auteur : voir la réponse de la conversation (niveaux du sudoku, saisie tactile des
polyominos, formes impossibles proposées comme défis, limites de calcul).

### 136. Sudoku et polyominos publiés, après discussion avec l'auteur (11 nov. 2026, soir)

**Décisions de l'auteur.** Les cinq niveaux du sudoku par techniques sont validés. Un indice discret doit
précéder le coup joué ; le bouton qui joue le coup s'appelle « Remplir une case » (et non « Un pas »). Les
polyominos se manipulent par glisser-déposer. Pas de formes impossibles pour le moment (à revoir plus tard) :
la case « garantir une solution » et le bouton « Est-ce possible ? » ont été retirés, toute forme proposée a été
pavée par la page. Tailles gardées : cadre de 12 sur 12 au plus, pièces de 5 cases au plus.

**Sudoku.** Trois aides : « Un indice » (teinte en vert la zone où une déduction est possible et en dit la
nature, sans case ni chiffre) ; « Remplir une case » (enchaîne les éliminations nécessaires, barrées dans les
cases, jusqu'à poser un chiffre, et explique) ; « Résoudre jusqu'au bout ». Chaque déduction du moteur porte
désormais `zone` et `discret`. Saisie : cliquer une case puis taper le chiffre au clavier (écoute sur la
fenêtre, règle du §125), ou touches sous la grille ; flèches, effacement, N pour les notes.

**Polyominos.** Glisser-déposer par événements de pointeur, depuis la réserve ou depuis le plateau : la pièce
suit le pointeur (calque `po-fantome`), l'emplacement visé est teinté en vert ou en orange, la pièce se pose au
lâcher ; lâchée hors de la forme, une pièce du plateau retourne à la réserve ; R et F tournent et retournent
pendant le déplacement, la case saisie restant sous le pointeur. Un déplacement de moins de 7 px reste un clic :
choisir une pièce, la poser sur une case, reprendre une pièce posée. La réserve n'est pas reconstruite pendant
un déplacement (l'élément saisi doit rester en place, pour le toucher). Vérifié à la souris ; le toucher n'a pu
être essayé que par émulation de la largeur, pas avec un vrai doigt.

Explorations : vingt-sept. Casse-têtes : neuf. Les documents `claude/prototype-*.js` du projet sont périmés :
la source est dans `activites/`.

### 137. Polyominos : défi « type TFJM² de Marie » et but du jeu affiché (11 nov. 2026, soir)

Demande de l'auteur. Une catégorie mise en avant (groupe « À la une » de la liste, précédée d'une étoile) et
proposée par défaut à l'ouverture : « type TFJM² de Marie », avec six pièces à volonté, le monomino, le domino,
le tromino droit, le tromino en L, le tétromino en T et le pentomino en X. But : recouvrir la forme avec le
moins de pièces possible. Un bandeau « But du jeu » est affiché en permanence sous les réglages, et son texte
dépend du défi (moins de pièces possible ; chaque pièce une fois ; pièces à volonté). Les boutons d'orientation
portent le nom de leur touche (R, F), rappelé aussi dans le message d'accueil.

Pour les autres défis, le nombre de pièces est imposé par l'aire (pièces de même taille) : le but reste de
réussir le pavage, ce que la page dit. Si l'auteur veut d'autres jeux de pièces de tailles mêlées, il suffit
d'ajouter une entrée `moins: true` à `MODES`.

**Minimum.** `minimum()` : recherche en profondeur sur la première case libre, pièces essayées de la plus grande
à la plus petite, élagage par (pièces posées) + ⌈cases restantes / 5⌉ ≥ meilleur connu, bornée à 400 000
nœuds. Rend le minimum et dit s'il est prouvé (recherche allée au bout). Contrôlé (Node), rectangles : 3 × 3 →
3 ; 4 × 4 → 4 ; 4 × 5 → 6 ; 5 × 5 → 7 ; 5 × 6 → 8 ; 6 × 6 → 10 ; 6 × 8 → 12 ; 8 × 8 → 16, tous prouvés (1 ms
à 1,2 s) ; 10 × 10 → 26 et 12 × 12 → 37, non prouvés (la page le dit). Le minimum n'est annoncé qu'une fois la
forme recouverte, pour comparer, comme dans « Tout éteindre ».

La liste des défis est groupée (`optgroup`) : À la une ; un seul type de pièce ; toutes les pièces d'une
taille ; une liste, chaque pièce une fois.
Compléments du même soir, à la demande de l'auteur : le but (« le moins de pièces possible ») est écrit dans le
chapeau, en tête de la partie « Jouer », dans le bandeau et dans le résumé de la carte ; la vignette de la carte
a été redessinée (les formes n'étaient pas alignées sur un quadrillage commun) : c'est maintenant un carré de
4 sur 4 pavé par un T, un L, un tromino droit et trois dominos, tous sur la même grille de 16 px.

### Note de la conversation Cours (11 nov. 2026) : champ `cours` complété

À la demande de l'auteur, la conversation Cours a ajouté les chapitres de MPSI concernés au champ `cours` de 14
activités (voir §42 de `MEMO_atlas_cours.md`) ; elle n'a rien changé d'autre dans `rubriques/activites.yaml`. Elle
vérifiera ce champ à chaque nouveau chapitre. Les pages de chapitre montrent maintenant, dans une carte
« Activités », les activités qui les citent.

### 138. Nim, ponts de Königsberg, promenade du cavalier (11 nov. 2026, soir)

**Décision de l'auteur : jeux à deux.** Un jeu à deux doit pouvoir se jouer avec un ami assis à côté, sur le
même écran. RÈGLE pour les prochains jeux à deux : un réglage « Adversaire » offre toujours « la page » et « un
ami, sur le même écran » ; dans le second cas la page arbitre (à qui le trait, coup permis, gagnant), nomme les
joueurs A et B avec deux couleurs, et propose « Rejouer la même » en plus de « Nouvelle partie ».

**`nim`** (premier jeu à deux). 2 à 6 tas, taille maximale 3 à 12, positions classiques ; cliquer un objet le
retire avec ceux qui le suivent. Contre la page : elle joue parfaitement (rend la somme de Nim nulle, sinon
retire un objet du plus grand tas) ou se trompe une fois sur deux ; on choisit qui commence. La page répond dans
le même geste que le coup du joueur (pas d'animation) et laisse en pointillés les objets qu'elle a pris.
Écriture en base 2 et somme de Nim sur demande ; « Un coup ». Théorème de Bouton démontré en entier (trois
faits et une récurrence). Contrôlé (Node) : le théorème, par recherche exhaustive, sur 3 072 positions de
quatre tas ; 3 ⊕ 4 ⊕ 5 = 2 ; 1 ⊕ 3 ⊕ 5 ⊕ 7 = 0. Source vérifiée : C. L. Bouton, Annals of Mathematics, 2ᵉ
série, vol. 3 (1901-1902), p. 35-39.

**`ponts`** (tracés d'un seul trait). Figures : Königsberg (multigraphe, arêtes multiples dessinées en arcs),
enveloppe ouverte, pentagone étoilé, deux carrés emboîtés, quatre points tous reliés, figure au hasard (4 à 8
sommets, connexe), figure vide. « Modifier la figure » : deux sommets cliqués créent un trait, un trait cliqué
s'efface. Degrés affichables. « Est-ce possible ? » : connexité puis décompte des sommets impairs. « Un trait » :
règle de Fleury, mise en œuvre par le test « ce qui reste est-il encore traçable depuis le sommet d'arrivée ».
Les deux sens du théorème d'Euler et le lemme des poignées de main sont démontrés dans la page. Contrôlé dans
le navigateur : les trois figures traçables le sont entièrement en suivant les conseils. Source vérifiée :
mémoire présenté le 26 août 1735, paru dans les Commentarii, tome 8 (daté de 1736, publié en 1741) ; réciproque
démontrée par Hierholzer.

**`cavalier`**. Échiquiers de 3 à 8 lignes et colonnes ; numérotation des passages, nombre de sorties sur
demande (règle de Warnsdorff, présentée comme une heuristique) ; « Un saut » et « Est-ce possible ? » par
retour arrière ordonné par nombre de sorties, borné, à trois réponses. L'argument des couleurs est démontré ; le
théorème de Schwenk (1991) est « admis ici ». Contrôlé (Node) contre une recherche exhaustive pour les plateaux
de 20 cases au plus : aucun parcours pour 3 × 3, 3 × 5, 3 × 6, 4 × 4 ; un parcours pour toutes les autres
tailles proposées, trouvé en moins de 30 ms. Cases en deux gris fixes, comme pour les dominos.

Explorations : vingt-sept. Casse-têtes : douze.

### 139. Coloriage de cartes, transvasements, carrés latins, Monty Hall ; message rouge quand le minimum n'est pas atteint (11 novembre 2026)

**Règle nouvelle (demande de l'auteur).** Quand le but d'un jeu est un minimum et que le joueur termine sans
l'atteindre, le message final n'est pas vert mais rouge : classe `.jeu-message.mieux` de `jeux.js` (couleur
`--rouge`). Appliquée à `polyominos`, `coloriage`, `transvasements`. Le vert (`.gagne`) reste pour la réussite
au minimum. `jeux.js` exporte aussi `TEINTES` et `NOMS_TEINTES` : sept teintes fixes (sans rouge) pour les jeux
qui colorient ; chaque couleur est doublée d'un numéro ou d'une lettre.

**`coloriage`** (casse-tête). Cartes sur quadrillage : au hasard (croissance de germes, 8 à 26 régions, 10 × 14),
rectangles superposés (côtés d'abscisses et d'ordonnées toutes distinctes, 12 × 16), roue à cinq quartiers.
Voisinage = côté commun de deux cases. Palette de six couleurs (touches 1 à 6), fautes directes seulement
(frontière épaisse rayée), minimum annoncé à la fin, indice par recherche d'un coloriage minimal prolongeant les
choix. Nombre chromatique exact par retour arrière. Démontré dans la page : deux couleurs pour les rectangles
superposés (parité) ; la roue exige quatre couleurs ; six couleurs suffisent, en admettant qu'une région a au
plus cinq voisines. Admis : théorème des quatre couleurs. Contrôlé (Node) : 1 600 cartes de rectangles, toutes
de nombre chromatique 2 et coloriées par la parité ; roue : 4, sans quatre régions mutuellement voisines ;
cartes au hasard : 3 ou 4. Sources vérifiées : conjecture de 1852, Kempe 1879, Heawood 1890, Appel et Haken 1976.

**`transvasements`** (casse-tête). Capacités 2 à 12, but réglable, six opérations (les opérations sans effet
sont grisées), quadrillage des états avec le parcours, minimum par parcours en largeur, « Un coup », « Est-ce
possible ? ». « Nouveau défi » ne tire que des défis réalisables d'au moins quatre opérations. Théorème démontré
en entier (invariant ; cycle « remplir A, verser dans B » et Bézout). Contrôlé (Node) : le théorème sur toutes
les capacités de 2 à 12 ; 3 et 5 → 4 : minimum 6, 8 par le cycle partant de A ; 3 et 5 → 1 : 4 opérations.

**`carres-latins`** (casse-tête). Jeu gréco-latin (officiers lettre latine + lettre grecque, réserve d'un
officier de chaque sorte) et jeu latin simple ; ordres 3 à 7 ; départ : grille vide, première ligne, un tiers,
la moitié. Solutions : i + j et 2i + j modulo n pour n impair, corps à quatre éléments pour n = 4, brouillées
par permutations. L'ordre 6 gréco-latin est proposé vide, annoncé sans solution dans le bandeau du but (choix
assumé : c'est le problème historique). Indice : la solution d'origine si la position la respecte, sinon retour
arrière plafonné à 40 000 essais, à trois réponses. Démontré : existence des carrés latins, construction pour n
impair, impossibilité à l'ordre 2, au plus n − 1 carrés orthogonaux, absence de carré orthogonal à la table de
ℤ/nℤ pour n pair. Admis : Tarry (1900-1901), Bose-Shrikhande-Parker (1960). Contrôlé (Node) : 200 solutions par
ordre, toutes valides ; aucune transversale dans ℤ/4ℤ ni ℤ/6ℤ. Source vérifiée : Euler, « Recherches sur une
nouvelle espèce de quarrés magiques », 1782.

**`monty-hall`** (exploration, probabilités). Trois vues : le jeu (3 à 10 portes, l'animateur ouvre n − 2
portes ; animateur qui sait, ou qui ouvre au hasard, la partie étant alors annulée s'il montre la voiture) ; un
mur de 300 parties coloriées selon la stratégie gagnante, que l'on peut ranger par couleur ; le carré des
probabilités (trois portes, porte 1 choisie, colonnes = place de la voiture, découpées selon la porte ouverte),
avec la préférence p de l'animateur par vingtièmes et l'observation choisie ; fractions exactes. Démontré :
1/n et (n − 1)/n ; Bayes : p/(1 + p). Contrôlé (Node, 400 000 parties) : 1/3, 2/3 ; au hasard 1/3, 1/3, 1/3
d'annulées ; dix portes au hasard : 0,1 ; 0,1 ; 0,8. Sources vérifiées : Selvin 1975, vos Savant 1990.

Explorations : vingt-huit. Casse-têtes : quinze.

### 140. Le jeu de go (11 novembre 2026, nuit)

Demande de l'auteur : un go en 9 × 9, selon la proposition faite (plateaux de 5, 7 et 9 lignes, la page ou un
ami pour adversaire, problèmes de vie et de mort). Module `activites/go.js`, en trois parties.

**Moteur (`plateau(n)`).** Voisins et diagonales précalculés ; `respire` (une chaîne a-t-elle une liberté,
parcours à pile), `chaine` (pierres et libertés), `poser` (prises, refus du suicide, point de ko simple),
`oeil`, `aire` (décompte par aire). Règle de répétition de la partie : aucune disposition du plateau ne revient
(ensemble `vus` des dispositions). Fin par deux passes ; la page propose les pierres mortes d'après le
propriétaire moyen de chaque case sur 400 parties finies au hasard (chaîne morte si la moyenne dépasse 0,4 en
faveur de l'adversaire), les joueurs corrigent en cliquant, « Reprendre la partie » ou « Valider le décompte ».
Komi au choix (0 ; 5,5 ; 6,5 ; 7,5). Libertés et chaînes à une liberté affichables. Clavier : flèches, Entrée,
P (écoute sur la fenêtre). Plateau en teintes fixes (bois, noir, blanc), identiques en clair et en sombre.

**Adversaire (`monteCarlo`).** Recherche arborescente de Monte-Carlo avec statistiques « tous les coups comme
premiers » (RAVE) ; parties au hasard qui ne remplissent pas leurs propres yeux ; calcul par tranches de 35 ms
pour ne pas figer la page ; trois durées (0,4 s ; 1,2 s ; 3 s). Après une passe adverse, la page passe si le
décompte du plateau tel quel lui donne la victoire. Mesuré (Node) : environ 11 000 parties par seconde sur
9 × 9 ; 20 victoires sur 20 contre un joueur au hasard avec 400 parties par coup ; 16 sur 16 pour 1 500 parties
contre 150 sur 7 × 7 ; sur 5 × 5 sans komi, Noir gagne d'environ 22 points contre lui-même (valeur théorique
25). Niveau réel face à un humain : non mesuré ; la page se présente comme un adversaire de débutant.
« Un conseil » : même recherche pendant 0,7 s, annoncée comme une suggestion.

**Vie et mort (`vieEtMort`, `probleme`).** Dix espaces intérieurs (trois en ligne, trois en coude, quatre en
ligne, en coude, en T, en carré, cinq en croix, en massue, six en fleur, en rectangle) sur un plateau de 9 :
l'espace est entouré de Blanc (voisinage à huit cases), lui-même entouré de Noir. Recherche exhaustive sans
table : seuls les points de l'espace se jouent, Blanc et Noir peuvent passer, deux passes = le groupe vit,
aucune disposition ne se répète le long d'une variante. Au plus 17 000 nœuds, 30 ms. L'utilisateur joue Noir, la
page défend parfaitement ; option « Blanc joue d'abord » ; « Un indice », « Où en est-on ? », « Renoncer : Blanc
vit ». Résultats (tableau calculé par la page à l'ouverture), conformes aux résultats classiques : trois en
ligne, trois en coude, quatre en T, cinq en croix, cinq en massue, six en fleur : le trait décide ; quatre en
ligne, quatre en coude, six en rectangle : vivants ; quatre en carré : mort même si Blanc commence. Contrôlé :
Blanc est une seule chaîne sans liberté extérieure dans les dix problèmes.

**Mathématiques de la page.** Démontré : une partie compte au plus 2 × 3^(n²) coups ; une chaîne à deux yeux
ne peut être prise. Calculé (Node, énumération) : 57, 12 675 et 24 318 165 dispositions légales pour n = 2, 3,
4. Admis ou cité : nombre de dispositions légales sur 19 × 19 (Tromp, 2016, environ 2,08 × 10^170, 1,2 % du
total, vérifié par recherche web) ; 5 × 5 résolu, Noir gagne tout le plateau (van der Werf, van den Herik,
Uiterwijk, 2003, vérifié). Le titre « Solving Go on Small Boards », ICGA Journal, est cité de mémoire.

**Niveaux de la page (demande de l'auteur, même nuit).** L'auteur trouvait la page forte et les libellés
« réfléchit peu, un peu plus, longtemps » peu parlants. Le réglage est désormais « Niveau de la page » : 1 ·
débutant (15 parties par coup, et un coup au hasard trois fois sur dix), 2 · facile (120, par défaut), 3 · moyen
(1 200), 4 · fort (10 000, plafonné à 8 s). Le niveau fixe un nombre de parties et non plus une durée : la force
ne dépend plus de l'appareil. Mesuré (Node, 9 × 9, komi 7,5) : débutant contre hasard 19 sur 20 ; facile contre
débutant 20 sur 20 ; moyen contre facile 16 sur 16 ; fort contre moyen 8 sur 8.

**Retouches du 12 novembre (demandes de l'auteur, qui a joué sur téléphone).**
- *Niveaux 2 et 3 relevés* : 250 et 3 000 parties par coup (au lieu de 120 et 1 200) ; 1 et 4 inchangés.
  Mesuré : facile contre débutant 20 sur 20 ; moyen contre facile 16 sur 16 ; fort contre moyen 11 sur 16.
- *« Arrêter et estimer »* : à tout moment, 600 parties finies au hasard donnent le propriétaire moyen de chaque
  intersection ; les intersections encore ouvertes reçoivent un carré estompé si la moyenne dépasse 0,3 en valeur
  absolue, et sont comptées dans un score annoncé comme « Estimation ». Pierres mortes proposées comme avant.
- *Arrêt automatique* (`arretAuto`, avant chaque coup, à partir de 2n coups joués, 300 parties) : si aucune
  intersection n'est « disputée » (moyenne inférieure à 0,8 en valeur absolue, soit moins de neuf parties sur
  dix pour le même joueur), la page ouvre le décompte estimé. L'auteur demandait un arrêt « quand plus rien n'est
  mathématiquement disputable » : le critère retenu est statistique et la page le dit ; un critère exact
  (algorithme de Benson) ne se déclencherait presque jamais dans une partie réelle.
- *Abandon de la page* : au trait, si elle gagne au plus 1 % de ces 300 parties, elle abandonne (partie finie,
  estimation affichée). « Annuler » et « Reprendre la partie » permettent de continuer ; l'arrêt automatique est
  alors suspendu jusqu'à la partie suivante (`G.sansArret`).

**Taquin (même demande).** Bouton « Revenir au départ » (position d'après le dernier mélange ou le dernier
échange, compteur remis à zéro). Une fois le taquin rangé, le message rappelle le minimum depuis la position de
départ (exact jusqu'à neuf cases ; minorant de Manhattan au-delà, annoncé comme tel).

**Polyominos (12 nov., demande de l'auteur, sur téléphone).** Un nouveau clic sur la pièce déjà choisie dans la
réserve la tourne d'un quart de tour, comme la touche R (utile au doigt, où il n'y a pas de clavier).
Ordre de la liste des défis, à sa demande : À la une ; une liste, chaque pièce une fois ; un seul type de
pièce ; toutes les pièces d'une taille.

Explorations : vingt-huit. Jeux et casse-têtes : seize.

### 141. Prototype NON PUBLIÉ : « Le compte est bon », pour une sous-rubrique de calcul mental (12 nov. 2026)

Demande de l'auteur : une sous-rubrique de calcul mental, avec un nombre du jour à atteindre à partir de six
nombres et des quatre opérations (interface donnée par une capture : cinq lignes « a op b = résultat », touches
C, +, −, ×, ÷, annuler, six plaques), en trois niveaux : 1, trois ou quatre étapes ; 2, cinq étapes et plusieurs
chemins ; 3, une seule solution. Prototype remis à l'auteur (page autonome) ; il n'est ni dans `activites/` ni
dans le catalogue. Source : document `claude/prototype-compte-est-bon.js` du projet.

**Choix faits, à discuter.**
- *Nombre du jour sans serveur* : une banque de tirages classés est embarquée dans le module ; l'indice du jour
  est le nombre de jours écoulés depuis le 1er janvier 2026 à Paris, modulo la taille de la banque. Tous les
  visiteurs ont donc le même tirage. « Un autre tirage » en prend un au hasard dans la banque.
- *Banque* (prototype : 150, 150 et 142 tirages ; à porter à 400 environ avant publication, une seconde de
  calcul par tirage) : plaques tirées parmi 1 à 10 en double, 25, 50, 75, 100 ; pour chaque tirage, toutes les
  suites d'opérations sont énumérées (résultats entiers strictement positifs ; sont écartées les opérations
  inutiles : fois 1, divisé par 1, a − b = b, a ÷ b = b). Chaque calcul est ramené à une forme normale (sommes
  et produits aplatis, opérandes triés) : deux solutions sont identiques si elles ont la même forme normale.
  Niveau 1 : minimum de 3 ou 4 opérations et au moins trois formes ; niveau 2 : minimum 5 et au moins trois
  formes ; niveau 3 : une seule forme. Outils : `gen.mjs`, `banque.mjs` (gardés dans /home/claude/proto, à
  verser dans `outils/activites_compte.mjs` à la publication).
- *Dans la page* : recherche du plus court calcul par approfondissement itératif (48 ms au plus), pour
  « Un indice » (deux temps : nature de la première opération, puis l'opération) et « Voir une solution ».
  Contrôlé : sur les 442 tirages, cette recherche retrouve le minimum inscrit dans la banque.
- Un clic sur un nombre remplit la prochaine case vide ; un clic sur un nombre de la ligne en cours le retire.
- Groupe du catalogue à créer (`calcul`), nom et couleur à décider avec l'auteur.

### 142. Sous-rubrique « Calcul mental » : « Le compte est bon » publié (12 nov. 2026)

**Décisions de l'auteur.** Nom de l'onglet : « Calcul mental » ; titre de l'activité : « Le compte est bon ».
Deux solutions qui ne diffèrent que par l'ordre des calculs sont identiques (définition du §141, acceptée).
Le niveau 3 impose cinq opérations. Tirage plus varié que celui du jeu télévisé. Banque de 400 tirages par
niveau. Le navigateur retient que le nombre du jour a été trouvé (mention « Fait »), sans empêcher de
recommencer. Couleur propre au groupe, distincte du bleu pétrole. La case du résultat est en surbrillance bleue.
D'autres activités de calcul mental viendront plus tard (idées : jeu du 24, ordres de grandeur, critères de
divisibilité, carrés et produits remarquables, fractions à comparer).

**Groupe `calcul`** du catalogue (`couleur: calcul`) : teinte `--activites-calcul` (indigo, #4051c4 en clair,
#9aa8ff en sombre), déclarée dans `gabarit.html` à côté de `--activites-jeu`, avec la règle
`[data-teinte="calcul"]`. Le module remplace `--activites-jeu` par cette teinte à l'intérieur de son cadre
`.jeu`. L'onglet est placé avant l'atelier. Les descriptions de la rubrique (menu, cartes de l'accueil, titre
« Explorer, jouer, calculer, construire », introduction « Quatre façons… ») citent le calcul mental.

**Tirage** (`outils/activites_compte.mjs`, graine fixe, `node outils/activites_compte.mjs 500`, une vingtaine
de minutes) : six nombres dont un, deux ou trois (55 %, 37 %, 8 %) parmi 25, 50, 75, 100 ; les autres parmi 1 à
12 (deux exemplaires chacun), 15 et 20. But de 101 à 999. Niveau 1 : minimum 3 ou 4 opérations, au moins trois
formes normales ; niveau 2 : minimum 5, au moins trois formes ; niveau 3 : minimum 5, une seule forme. La banque
(1 200 chaînes « plaques:but:minimum », 48 Ko) est inscrite dans `activites/compte-est-bon.js` (constante
`BANQUE`). Contrôlé : la recherche de la page retrouve le minimum inscrit pour les 1 200 tirages (68 ms au
plus). Le nombre du jour est le tirage d'indice (jours depuis le 1er janvier 2026 à Paris) modulo 400 : la
liste revient au bout de 400 jours ; pour la renouveler, changer la graine et régénérer.

**Mémoire** : `localStorage`, clé `atlas-compte-est-bon`, valeur `{ jour, faits: { niveau: opérations } }`,
ignorée dès que le jour change ; le meilleur nombre d'opérations est gardé ; rien n'est noté si la solution a
été affichée avant la réussite, ni pour un tirage libre. La page le dit (« rien n'est envoyé »).

Le document `claude/prototype-compte-est-bon.js` du projet est périmé : la source est dans `activites/`.

**Retouches du même jour (demandes de l'auteur).** (1) Tirage élargi : les petits nombres vont de 1 à 20 (1 à
12 en deux exemplaires, 13 à 20 en un seul), et non plus 1 à 12, 15 et 20 ; banque régénérée (graine
2026111201) : 400, 400 et 396 tirages (le niveau 3, plus rare, n'en a fourni que 396 sur 520 tirages essayés ;
chaque niveau tourne sur sa propre longueur). Les nombres du jour ont donc changé le 12 novembre en cours de
journée. Contrôle refait sur les 1 196 tirages. (2) La flèche n'efface plus une ligne entière : après une ligne
calculée, elle retire seulement le second nombre, la ligne redevenant incomplète ; puis l'opération, puis le
premier nombre.

Explorations : vingt-huit. Jeux et casse-têtes : seize. Calcul mental : une activité.

### 143. Prototypes NON PUBLIÉS : sous-rubrique « Raisonner » (12 nov. 2026)

Demande de l'auteur : un prototype de la sous-rubrique « Raisonner » proposée (démonstrations à remettre en
ordre, erreurs à trouver), en rouge, celui du logo et du titre de l'accueil (`--rouge`). Page autonome remise à
l'auteur. Rien n'est dans `activites/` ni dans le catalogue. Sources dans le dépôt, hors du site :
`outils/activites_prototypes/ordonner.js` et `erreur.js` ; `page_autonome.py` (dans le même dossier) fabrique
une page autonome à partir d'un module installé provisoirement dans `activites/` (les chemins y sont ceux de la
session de travail ; les fichiers de KaTeX sont pris sur le site en ligne, sans quoi les formules restent en
LaTeX brut quand la page est ouverte hors du site).

**Pour publier** : déplacer les deux modules dans `activites/` ; ajouter au catalogue le groupe `raisonner`
(`couleur: raison`) et les deux activités ; dans `gabarit.html`, la règle
`[data-teinte="raison"] { --o: var(--rouge) !important; }` ; compléter les descriptions de la rubrique.

**`ordonner`.** Une pièce = un énoncé, des étapes, un intrus. Chaque étape porte ses dépendances, chacune avec
la phrase dite quand elle manque (« cette étape emploie l'entier k, qui n'a pas encore été introduit »).
« Vérifier » (sur demande seulement) parcourt la démonstration : intrus (avec l'explication de sa faute),
première dépendance manquante, ou étapes manquantes. Tout ordre compatible avec les dépendances est accepté.
Pose par clic, flèches pour monter et descendre, croix pour renvoyer en réserve ; pas encore de glisser-déposer.
Trois pièces : irrationalité de √2 (intrus : réciproque prise pour l'énoncé direct), infinité des nombres
premiers (intrus : « donc N est premier » ; 30 031 = 59 × 509, vérifié), somme des n premiers impairs par
récurrence (intrus : hypothèse « pour tout n »). Contrôlé (Node) sur les 720 ordres de chaque pièce : un seul
ordre accepté pour les deux premières, quatre pour la récurrence (l'initialisation peut venir après l'hérédité).

**`erreur`.** Une pièce = un raisonnement en lignes numérotées, dont une fautive. Clic sur une ligne : si elle
est juste, la page dit pourquoi et la marque ; si c'est la faute, elle l'explique et donne « À retenir ».
Nombre d'essais compté. Trois pièces : 1 = 2 (division par a − b = 0), 2 > 3 (division d'une inégalité par
ln(1/2) < 0), les chevaux de même couleur (hérédité fausse pour n = 1).

**Questions posées à l'auteur** : une activité par genre avec une liste de pièces (choix du prototype), ou une
carte par pièce ; glisser-déposer ; nombre et choix des pièces ; plusieurs intrus par pièce ; mémoire des pièces
réussies.

### 144. Sous-rubrique « Raisonner » publiée (12 nov. 2026)

**Décisions de l'auteur.** Une liste de pièces par activité, avec un filtre par niveau en plus de la liste
déroulante (il prévoit beaucoup de démonstrations, surtout en Maths Sup et en Maths expertes). Glisser-déposer.
Deux intrus possibles, comme réglage de difficulté. Une dizaine de démonstrations de Maths Sup, prises dans le
cours du site. Mémoire des pièces réussies, sans empêcher de les refaire. Sur téléphone, la mention de l'état
d'une ligne passe sous la ligne. Couleur : `--rouge`, par `couleur: raison` et la règle `[data-teinte="raison"]`
du gabarit. Onglet placé entre « Calcul mental » et l'atelier. Descriptions de la rubrique complétées (« Cinq
façons… », « Explorer, jouer, calculer, raisonner, construire »).

**`activites/raisonner.js`** (module d'appui, pas une activité) : liste `NIVEAUX`, styles communs `cssRaison`
(teinte, puces de niveau, mention « Fait », lien vers le cours), mémoire `localStorage` sous la clé
`atlas-raisonner` : `{ ordonner: { id: 1 + nombre d'intrus }, erreur: { id: essais } }`, meilleure valeur gardée.

**`ordonner`** : quatorze pièces. Première : irrationalité de √2. Terminale : somme des premiers impairs, suite
croissante non majorée. Maths expertes : infinité des nombres premiers. Maths Sup (dix, rédigées d'après les
chapitres du cours, relus dans les PDF) : unicité de la limite, suite convergente bornée, limite monotone
(ma-07) ; lemme de Gauss (ma-12) ; Rolle, accroissements finis (ma-09) ; injectivité et noyau (ma-14) ; Cantor
(ma-02) ; Cauchy-Schwarz (ma-19) ; divergence de la série harmonique (ma-20). Chaque pièce : `id`, `niveau`,
`cours` (lien « Lire la démonstration dans le cours »), étapes avec dépendances et phrases d'explication, deux
intrus avec leur réfutation ; le réglage « Intrus » en retient zéro, un (défaut) ou deux. Champ facultatif
`blocs` (texte) avec `bloc` par étape : les étapes d'un même bloc doivent rester contiguës (les deux sens de
l'équivalence, pour « injectivité et noyau »). Contrôlé (Node) sur toutes les permutations de chaque pièce :
ordres acceptés 1, 4, 1, 1, 1, 2, 1, 2, 1, 2, 2, 2, 2, 6 ; tout intrus est refusé ; toute dépendance renvoie à
une étape existante. Glisser-déposer par événements de pointeur : à la souris, la phrase se saisit n'importe où ;
au doigt, seulement par sa poignée (⋮⋮), pour que la page défile encore ; trait d'insertion rouge ; une phrase
lâchée sur la réserve y retourne. Vérifié à la souris dans le navigateur, et au doigt par événements simulés
(pas avec un vrai doigt).

**`erreur`** : huit pièces. Première : 1 = 2 (division par zéro), 2 = 1 par dérivation (nombre de termes
variable). Terminale : 2 > 3 (signe de ln ½), chevaux de même couleur, (1 + 1/n)ⁿ → 1 (forme indéterminée),
0 = 1 par parties (primitives à constante près). Maths expertes : 12 divise 6 (simplification d'une
congruence). Maths Sup : 0 = 1 par la série 1 − 1 + 1 − … (somme inexistante). Les explications des lignes
justes ne désignent jamais la ligne fautive : elles disent seulement que l'erreur est plus haut.

**Pour ajouter une pièce** : un objet de plus dans `PIECES` du module ; relancer le contrôle des permutations
(le script est décrit ci-dessus : toutes les permutations des étapes passées à `verifier`) et regarder le rendu
des formules. Idées en attente : valeurs intermédiaires par dichotomie, Bézout, division euclidienne, formule
du binôme, théorème du rang, Lagrange ; erreurs : triangles tous isocèles (demande une figure), 0,999… < 1,
interversion de limites.

### 145. « Raisonner » : soixante-dix démonstrations et soixante-dix erreurs de plus, thèmes de Maths Sup (12 nov. 2026)

**Demande de l'auteur.** Liste déroulante coupée sur téléphone ; dix démonstrations de Première, quinze de
Terminale, quinze de Maths expertes, trente de Maths Sup avec un classement par thème ; autant pour
« Trouver l'erreur ».

**Totaux.** `ordonner` : 84 pièces (Première 11, Terminale 17, Maths expertes 16, Maths Sup 40 : fondements 4,
algèbre 7, algèbre linéaire 8, analyse 16, probabilités 5). `erreur` : 78 pièces (12, 19, 16, 31 : fondements 4,
algèbre 6, algèbre linéaire 7, analyse 11, probabilités 3).

**Fichiers.** Les pièces d'origine restent dans `ordonner.js` et `erreur.js` (tableau `ANCIENNES`, écriture
longue avec `K(...)`). Les nouvelles sont dans huit modules d'appui, un par activité et par niveau :
`ordonner-premiere.js`, `ordonner-terminale.js`, `ordonner-expertes.js`, `ordonner-sup.js`, et de même
`erreur-*.js` ; chacun exporte par défaut un tableau, et `PIECES = ANCIENNES.concat(premiere, terminale,
expertes, sup)`. Écriture compacte, dans `raisonner-outils.js` :
- ``T`texte avec $formule$` `` : gabarit étiqueté, barres obliques inverses écrites une seule fois, formules
  entre dollars changées en `<span class="kx">` (les `<` et `&` des formules sont échappés). Ne jamais y écrire
  `${`.
- `demo(id, niveau, theme, cours, nom, enonce, etapes, intrus)` : étapes `[texte, dépendances, apport]`, où les
  dépendances sont les lettres des étapes requises (`'ab'`) et l'apport un groupe nominal qui sert à fabriquer
  le message « Cette étape s'appuie sur …, qui ne figure pas encore plus haut. » ; intrus `[texte, pourquoi]`,
  toujours deux.
- `faux(id, niveau, theme, cours, nom, annonce, lignes, pourquoi, retenir, indice)` : lignes `[texte,
  justification]` ; la ligne fautive est celle qui n'a pas de justification (une seule). Les justifications des
  lignes placées après la faute se terminent par la constante `H` (« Si la ligne est fausse, c'est qu'une erreur
  a été commise plus haut. »).

**Thèmes.** Champ `theme` des pièces de Maths Sup : `fondements`, `algebre`, `lineaire`, `analyse`,
`probabilites` (liste `THEMES` de `raisonner.js`). `raisonner.js` porte maintenant les filtres communs aux deux
activités : `filtrer`, `pucesNiveaux`, `pucesThemes`, `options`. La rangée de thèmes (`#od-themes`,
`#er-themes`) n'apparaît que lorsque le niveau « Maths Sup » est choisi ; changer de niveau remet le thème sur
« Tout ». La liste déroulante est groupée (`optgroup`) par niveau sous « Tous », par thème sous « Maths Sup ».

**Liste coupée sur téléphone.** L'étiquette de la liste est `label.rz-choix` : boîte flexible, la liste occupe
toute la largeur disponible et ne dépasse plus du cadre (`min-width: 0`, `max-width: 100 %`) ; à 640 px et
moins, l'étiquette passe au-dessus de la liste. La barre du haut (`.bar.top`) empile niveaux et thèmes.

**Contrôles.** `node outils/activites_raisonner.mjs` : toutes les permutations des étapes de chaque
démonstration passées à `verifier` (ordre écrit accepté, intrus refusés, dépendances existantes, thème présent
en Maths Sup), et, pour les erreurs, une seule ligne fautive et aucun champ vide. Il affiche les pièces qui
admettent plusieurs ordres : à relire à chaque ajout, pour qu'aucun ordre accepté ne se lise mal (une étape
qui emploie une notation doit dépendre de celle qui l'introduit ; éviter « par ailleurs », « réciproquement »
dans une étape sans dépendance). Nombres vérifiés en Python : produits de matrices, $2^{340} \equiv 1
\pmod{341}$ et $341 = 11 \times 31$, $n^2 + n + 41$ premier de 0 à 39, 118 mains avec au moins un as,
$V = 35/12$ pour un dé, somme de la série réordonnée ($\frac12 \ln 2$). Navigateur : les 84 et 78 pièces
affichées une à une (avec deux intrus ; chaque ligne cliquée pour les erreurs), clair à 1280 px et sombre à
375 px, aucune formule en erreur, aucun débordement.

**Limites.** Les 140 pièces ont été rédigées et relues par leur seul auteur, sans relecture indépendante. Les
démonstrations de Maths Sup suivent les énoncés classiques du programme ; elles n'ont pas été confrontées
ligne à ligne aux PDF du cours comme l'avaient été les dix premières. Résultats cités sans démonstration
dans les explications : irréductibles de $\mathbb{R}[X]$, convergence et somme de la série harmonique alternée,
réordonnement des séries absolument convergentes (signalé « admis ici », hors programme de première année).

**Relecture du 12 nov. (demande de l'auteur), par la même conversation.** Les 70 démonstrations nouvelles ont
été relues une à une sur leur texte affiché (énoncé, étapes, dépendances, intrus et réfutations) ; les 70
erreurs sur leur source. Six retouches, aucune faute mathématique dans une étape ou une ligne : Bézout (pourquoi
l'ensemble n'est pas vide) ; somme directe (un intrus faible, « f − f′ = g − g′ », remplacé par la confusion
entre somme et réunion) ; Bienaymé-Tchebychev (réfutation exacte seulement si X n'est pas constante) ;
König-Huygens (l'intrus mène par hasard à la bonne formule, ce que la réfutation dit maintenant) ; encadrement
(fin de réfutation obscure) ; « 1 = 2 avec des matrices » (phrase « à retenir » maladroite). Les 22 pièces
d'origine (§144) n'ont pas été relues à cette occasion. Ce n'est toujours pas une relecture indépendante.

### 146. Audit des démonstrations et soixante-neuf pièces de plus (12 nov. 2026)

**Demande de l'auteur.** Un audit de ce qui manque en Première, Terminale (spécialité), Maths expertes et Maths
Sup ; puis, toutes les propositions retenues, sauf les démonstrations trop courtes, trop longues ou reposant
sur une figure.

**Méthode de l'audit.** Lycée : comparaison des pièces en ligne avec les rubriques « Démonstrations » des
programmes officiels (Terminale : annexe du programme de spécialité, Éduscol ; Maths expertes : programme de
juin 2019, education.gouv.fr ; Première : copie du programme hébergée par l'académie de Bordeaux, dont la date
n'a pas pu être établie). Maths Sup : le programme de MPSI ne fixe pas de liste ; choix guidé par les chapitres
du cours sans pièce et par les théorèmes structurants absents.

**Ajouts (`ordonner` : 153 pièces).** Première 19 (+8) : racine carrée non dérivable en 0, tangente, cercle de
diamètre [AB], somme et produit des racines, unicité et propriété fondamentale de l'exponentielle, probabilités
totales, vecteur normal. Terminale 29 (+12) : limites de l'exponentielle, x ln x, convexité et tangentes,
projeté orthogonal, équation d'un plan, aire et primitive, intégrale et primitive, k succès, variance
binomiale, Pascal par le calcul, y′ = ay + b, loi faible. Maths expertes 27 (+11) : zⁿ − aⁿ, factorisation par
z − a, au plus n solutions, binôme par récurrence, addition du cosinus, conjugué d'un produit, chemins et
matrice d'adjacence, chaîne de Markov, inégalité triangulaire, existence de la division euclidienne et de la
décomposition en facteurs premiers. Maths Sup 78 (+38) : fondements 9, algèbre 15, algèbre linéaire 17,
analyse 28, probabilités 9.

**Écartées, comme convenu.** Trop courtes : |z|² = z z̄, module d'une puissance, termes généraux des suites
arithmétiques et géométriques. Reposant sur une figure : cos et sin de π/4 et π/3. Trop longues : déterminant
d'un produit, Heine, lemme d'échange. La croissance comparée de xⁿ et de l'exponentielle n'a pas été ajoutée
(variante de la pièce existante).

**Pièce montrée sous deux niveaux.** Champ facultatif `aussi` (liste de niveaux) : `bezout` et `gauss`, rangées
en Maths Sup, apparaissent aussi sous « Maths expertes », où le programme les demande ; `filtrer` et
`pucesNiveaux` en tiennent compte (la puce « Maths expertes » affiche donc 29). Sous « Tous », une pièce n'est
listée qu'une fois, à son niveau principal.

**Doublons assumés entre niveaux**, avec des démonstrations différentes : binôme (récurrence en Maths expertes,
dénombrement en Maths Sup), factorisation par z − a (par zᵏ − aᵏ en Maths expertes, division euclidienne en
Maths Sup), loi faible des grands nombres, convexité et tangentes (signe de f″ en Terminale, accroissements
finis en Maths Sup).

**Contrôles.** `node outils/activites_raisonner.mjs` : aucun problème ; ordres multiples relus (deux étapes
reformulées pour se lire dans tout ordre accepté : Lagrange, Riemann). Les 153 pièces affichées une à une avec
deux intrus, clair 1280 px et sombre 375 px : aucune formule en erreur, aucun débordement. Rédaction et
relecture par la même conversation, sans relecture indépendante ; les 69 pièces n'ont pas été confrontées aux
PDF du cours.

### 147. « Trouver l'erreur » : audit et quarante-quatre pièces de plus ; retouche du « Compte est bon » (12 nov. 2026)

**Demande de l'auteur.** Le même travail que pour les démonstrations (§146), pour « Trouver l'erreur ». Et, dans
« Le compte est bon », qu'un clic sur la dernière case remplie la vide.

**Le compte est bon.** Dans la dernière ligne calculée, tant que la ligne suivante n'est pas commencée, le second
nombre est un bouton (`data-defaire`) qui appelle `annuler()` : la plaque redevient disponible, le résultat
disparaît, la ligne redevient incomplète. C'est le même effet que la flèche. Texte « Comment jouer » complété.

**Méthode de l'audit.** Il n'existe pas de liste officielle d'erreurs : choix parmi les fautes réellement
commises (règle appliquée hors de son domaine, réciproque prise pour l'énoncé, hypothèse oubliée, objet supposé
exister), en visant d'abord les chapitres sans pièce : p-03, p-06, me-08, me-09, ma-06, ma-11, ma-19, ma-22.

**Ajouts (`erreur` : 122 pièces).** Première 20 (+8) : sinus et racine carrée, vecteur directeur ou normal,
suite u(n+1) = f(u(n)) avec f croissante, dérivée d'un quotient, P(A ∪ B), signe d'un produit, e^x × e^x,
norme d'une somme. Terminale 28 (+9) : limite nommée avant d'exister, composée oubliée, logarithme d'un
quotient, intégrale et aire, couples et paires, P(A ∩ B) sans indépendance, vecteur normal par un seul
vecteur, dérivée du cosinus, continue donc dérivable. Maths expertes 23 (+7) : chaîne de Markov qui alterne,
connexe donc eulérien, rectangle donc isocèle, partie imaginaire, 1 premier, carrés congrus, matrice
nilpotente. Maths Sup 51 (+20) : fondements 7, algèbre 10, algèbre linéaire 11, analyse 18, probabilités 5.
Tous les chapitres du lycée et de Maths Sup ont désormais au moins une pièce dans l'une des deux activités.

**Erreur de mise en page trouvée et corrigée.** Les boîtes internes de KaTeX (accents comme les flèches de
vecteurs, fractions) débordent de trois cadratins au-dessus de leur ligne ; dans « Trouver l'erreur », celles de
la ligne 2 de « 5 = 7 avec des normes » recouvraient le centre de la ligne 1, si bien qu'un clic sur la ligne 1
pouvait désigner la ligne 2. Règle ajoutée à `cssRaison` : `.activites-act .jeu .katex { pointer-events: none }`,
valable pour les deux activités (le glissement d'une étape saisie par une formule fonctionne toujours, vérifié).
Le contrôle par navigateur teste maintenant, pour chaque ligne, que son centre n'est pas recouvert.

**Contrôles.** `node outils/activites_raisonner.mjs` : une seule ligne fautive par pièce, aucun champ vide. Les
122 pièces ouvertes une à une et toutes leurs lignes cliquées, sombre 375 px et clair 1280 px : aucune formule
en erreur, aucun débordement, aucune ligne recouverte. Rédaction et relecture par la même conversation.

### 148. « Raisonner » : bouton « Au hasard » (12 nov. 2026)

Demande de l'auteur : tirer une démonstration ou un raisonnement au hasard, en respectant les filtres, pour
qu'un élève s'entraîne sans avoir à choisir. Bouton `#od-hasard` / `#er-hasard` (classe `rz-hasard`), à côté de
la liste ; sur téléphone, sur toute la largeur, sous la liste. `auHasard(V, P, M)` de `raisonner.js` : tirage
uniforme parmi les pièces visibles (niveau, et thème en Maths Sup), de préférence parmi celles qui ne sont pas
marquées « faites » dans la mémoire du navigateur, et jamais la pièce affichée s'il y en a d'autres ; quand
tout est fait, le tirage porte sur toutes les autres. Vérifié : 40 tirages sous « Maths Sup, Probabilités »
dans chaque activité, toutes les pièces du filtre sorties, aucune hors filtre, aucune répétition immédiate.

### 149. Le compte est bon : retirer une opération d'un clic (12 nov. 2026)

Demande de l'auteur. L'opération placée est maintenant un bouton. Dans la ligne en cours (`data-oter="op"`),
le clic vide la case de l'opération. Dans la dernière ligne calculée, tant que la suivante n'est pas commencée
(`data-defaire="op"`, fonction `oterOperation`), le clic retire l'opération et le résultat : les deux nombres
restent en place, et choisir une autre opération recalcule aussitôt la ligne. La flèche continue d'effacer une
case à la fois. Vérifié à 375 px : retrait en cours de ligne, retrait après calcul, nouvelle opération, puis
deux annulations.

### 150. Le compte est bon : niveaux 1 et 2 abaissés (12 nov. 2026)

Demande de l'auteur, qui trouvait les calculs trop difficiles : baisser légèrement la difficulté. Niveau 1 :
minimum de 2 ou 3 opérations (au lieu de 3 ou 4) et au moins quatre formes normales (au lieu de trois) ; dans
la banque, 89 tirages en 2 opérations et 311 en 3. Niveau 2 : minimum de 4 opérations (au lieu de 5), au moins
trois formes ; cinq des six nombres suffisent. Niveau 3 inchangé (5 opérations, une seule forme), puisque
c'est la définition donnée par l'auteur au départ ; ses 396 tirages sont ceux du §142. Le tirage des plaques
est inchangé (petits nombres de 1 à 20, un à trois grands).

`outils/activites_compte.mjs` porte les nouveaux critères et accepte une graine en second argument. Les deux
listes viennent de deux fabrications menées en parallèle (`node outils/activites_compte.mjs 230 2026111202` et
`… 230 2026111203`, quatre minutes chacune), entrelacées, dédoublonnées et coupées à 400 ; la liste du niveau 2
est décalée de 137 rangs pour que les niveaux 1 et 2 n'aient jamais les mêmes six nombres le même jour.
Contrôle : la recherche de la page retrouve le minimum inscrit pour les 1 196 tirages (60 ms au plus). Les
nombres du jour des niveaux 1 et 2 ont donc changé le 12 novembre en fin d'après-midi ; la mention « Fait »
déjà acquise ce jour-là reste affichée. Libellés du réglage, chapeau, « Comment jouer », catalogue et
Nouveautés mis à jour.

### 151. Quatre activités : contre-exemple, nécessaire ou suffisant, dix calculs, parcours du jour (12 nov. 2026)

**Demande de l'auteur.** Mettre en place quatre des idées proposées : le contre-exemple et « nécessaire ou
suffisant », avec les mêmes filtres que les deux activités de « Raisonner » ; des séries de calcul chronométrées
et un parcours du jour, dont la difficulté suit la classe (Première, Terminale, Maths Sup).

**`contre-exemple`** (groupe `raisonner`). Un énoncé faux, quatre objets présentés dans un ordre tiré au hasard,
un seul contre-exemple ; un mauvais choix est expliqué (hypothèse non vérifiée, ou conclusion vérifiée aussi) et
l'on cherche encore ; essais comptés. 46 pièces dans `contre-exemple-pieces.js` (Première 9, Terminale 9, Maths
expertes 8, Maths Sup 20 : fondements 3, algèbre 4, algèbre linéaire 4, analyse 7, probabilités 2), écrites
avec `contre(id, niveau, theme, cours, nom, enonce, [[objet, pourquoi, bon?] × 4], retenir)`. Mémoire sous
`contre` dans `atlas-raisonner`. Les objets ont été choisis pour qu'un seul réfute l'énoncé (vérifié à la
rédaction : par exemple, pour det(A + B), trois des quatre couples de matrices vérifient l'égalité).

**`implication`**, titre « Nécessaire ou suffisant ? » (groupe `raisonner`). Un cadre, deux propriétés A et B,
quatre réponses (A ⇒ B seulement, B ⇒ A seulement, A ⇔ B, aucune), un seul essai, puis la raison ou le
contre-exemple de chaque sens. 67 pièces dans `implication-pieces.js` (13, 15, 12, 27 : fondements 5, algèbre
5, algèbre linéaire 6, analyse 8, probabilités 3), écrites avec `imp(id, niveau, theme, cours, nom, cadre, A,
B, [vrai?, texte], [vrai?, texte])`. Répartition des réponses : 24, 17, 23, 3. Mémoire sous `implication`.

Les deux activités reprennent filtres, liste groupée, « Au hasard » et mémoire de `raisonner.js`.

**`serie`**, titre « Dix calculs » (groupe `calcul`). Classe, thème ou mélange, dix questions à quatre réponses,
chronomètre lancé par « Commencer », touches 1 à 4, bilan question par question, meilleur résultat par thème
(`atlas-serie` : `{ "classe/thème": [justes, secondes] }`, d'abord le nombre de réponses justes, puis le
temps). Les questions sont fabriquées par `serie-calculs.js` : 22 familles (Première 8 : carrés, pourcentages,
fractions, puissances, discriminants, nombres dérivés, suites, cosinus et sinus ; Terminale 7 : logarithmes et
exponentielles, dérivées, intégrales, limites, coefficients binomiaux, sommes, loi binomiale ; Maths Sup 7 :
complexes, déterminants, congruences, sommes, limites usuelles, dérivées en 0, intégrales usuelles). Chaque
fabrique rend l'énoncé, la réponse exacte (entiers, fractions réduites) et des réponses fausses obtenues par une
règle erronée précise ; `question()` en garde trois distinctes. Les limites et intégrales usuelles viennent de
tables. Pas d'animation : seul le chronomètre avance, après action de l'utilisateur.

**`parcours`**, « Parcours du jour » (sans groupe : son propre intercalaire, placé en tête). Classe choisie une
fois (`atlas-parcours` : `{ niveau, jour, faits }`, les étapes faites étant oubliées le lendemain ou si l'on
change de classe). Six étapes : compte est bon (niveau 1, 2 ou 3 selon la classe), dix calculs (mélange de la
classe), démonstration, erreur, contre-exemple, implication du jour. `jour.js` porte la date à Paris, la
mémoire, `pieceDuJour(PIECES, niveau, activité)` (rang = numéro du jour + décalage propre à l'activité, modulo
le nombre de pièces du niveau ; la pièce est donc la même pour tous), et le passage d'une étape à l'activité :
le parcours dépose une demande dans `sessionStorage` (`atlas-parcours-ouvrir`), l'activité la lit en se
montant, se règle sur la classe et la pièce du jour, puis, une fois l'étape réussie, la marque (`validerPiece`,
`valider`) et affiche « Revenir au parcours du jour ». Le compte est bon garde sa propre mémoire, que le
parcours lit. En Terminale, le parcours ne puise pas dans les pièces de Maths expertes (dit dans la page).
Une étape réussie sans passer par le parcours est comptée aussi, si une classe a été choisie.

**Catalogue.** Quatre entrées ; introduction de la rubrique et des groupes `calcul` et `raisonner` complétées ;
entrée des Nouveautés du 12 novembre complétée. Fiche de l'édifice citée pour la logique :
`log.l-connecteurs`.

**Contrôles.** `node outils/activites_raisonner.mjs` vérifie désormais aussi les implications, les
contre-exemples (une seule bonne réponse sur quatre) et les fabriques de calculs (quatre réponses distinctes,
séries de dix). Réponses des 22 familles relues sur échantillon. Navigateur, sombre 375 px et clair 1280 px :
les 67 implications et les 46 contre-exemples affichés et joués, 75 séries complètes couvrant toutes les
familles, aucune formule en erreur, aucun débordement ; parcours de Terminale suivi étape par étape (pièce du
jour ouverte, étape marquée au retour). Rédaction et relecture par la même conversation.

Explorations : vingt-huit. Jeux et casse-têtes : seize. Calcul mental : deux activités. Raisonner : quatre.
Parcours du jour : une.

### 152. Contre-exemples et implications étoffés, classe « Terminale + Maths expertes », parcours orange, relecture par deux agents (12 nov. 2026)

**Inventaire.** Les 49 chapitres du cours (p-01 à p-08, t-01 à t-10, me-01 à me-09, ma-01 à ma-22) ont été
passés en revue : chacun a désormais au moins une pièce dans « Le contre-exemple » et dans « Nécessaire ou
suffisant ? ». Le contre-exemple passe de 46 à **81** énoncés (16, 16, 14, 35) ; les implications de 67 à
**107** couples (20, 24, 19, 44). Les listes `cours:` des deux entrées du catalogue citent les 49 chapitres.

**Classe « Terminale + Maths expertes ».** `jour.js` : `NIVEAUX_PARCOURS` a quatre classes, et `NIVEAUX_DE`
dit dans quels niveaux de pièces puise chaque classe (`expertes` → `terminale` et `expertes`). Les quatre
modules de pièces ouvrent la pièce du jour avec **son propre** niveau (`niveau = P.niveau`). Le compte est bon
y est au niveau 2. « Dix calculs » : `FAMILLES.expertes` = les sept thèmes de Terminale et cinq thèmes de
l'option (nombres complexes, PGCD, divisions euclidiennes, congruences, déterminants d'ordre 2 écrits « le
déterminant de la matrice », sans barres) ; 34 familles au total.

**Couleur.** Le parcours prend l'orange des Annales : `couleur: annales` au catalogue, règle
`[data-teinte="annales"] { --o: var(--r-annales) }` dans le gabarit (onglet, carte, vignette), et
`--activites-jeu: var(--r-annales)` dans `parcours.js` (cadre).

**Relecture indépendante (deux agents, lecture seule).** Implications : 107 relues, aucune valeur de vérité
fausse ; corrigé d'après le rapport : justifications de non-indépendance (`variance-somme`,
`esperance-produit`), ensemble d'arrivée (`composee-surjective`), polynôme non nul (`racine-multiple`),
cadre de `dl-derivable` et de `droites-paralleles`, argument de `inflexion` et de `derivee-extremum`,
preuve élémentaire de `divisible-six`, suites définies dès le rang 0, théorème d'Euler marqué « admise ici »
(le chapitre me-06 ne le traite pas). Contre-exemples : 81 relus, un seul objet réfutant à chaque fois ;
corrigé : « à retenir » de `sans-racine`, `anneau-integre`, `derivee-nulle`, `sinus-somme`, distracteur non
trivial dans `primitive-carre`, Euler « admis ici ». Calculs : 74 324 questions tirées, 71 581 réponses
recalculées sans écart ; corrigé : « 1n » dans `limites2`, distracteurs du PGCD (désormais des diviseurs de
l'un des deux nombres), fractions de l'énoncé irréductibles, plus de « g^{1} » dans `puissances`, distracteur
nul des pourcentages. Laissé en l'état : distracteurs de `integrales2` éliminables au signe quand la borne
inférieure est négative, carrés repérables au chiffre des unités.

**Contrôles.** `outils/activites_raisonner.mjs` : « Aucun problème. » Navigateur, sombre 375 px et clair
1280 px : 107 implications, 81 contre-exemples, séries de toutes les familles des quatre classes, parcours
de la classe expertes suivi étape par étape, aucune erreur de page, aucun débordement.

### 153. « Remettre en ordre » et « Trouver l'erreur » relus par deux agents indépendants (12 nov. 2026)

Demande de l'auteur. Deux agents, en lecture seule, un par activité ; les quatre activités de « Raisonner » et
« Dix calculs » ont donc toutes reçu une relecture indépendante (§152 pour les trois autres).

**Remettre en ordre (153 pièces relues).** Aucune démonstration fausse dans l'ordre écrit. Corrigé :
- `premiers` (pièce d'origine) : l'intrus « donc N est premier » était une déduction valide sous l'hypothèse
  absurde ; remplacé par « le produit de nombres premiers augmenté de 1 est toujours premier », réfuté par
  30 031 = 59 × 509 ;
- trois réfutations inexactes : `tangente` (p = f(a) aussi quand f′(a) = 0), `bayes` (égalité aussi quand
  P(A ∩ B) = 0), `poignees` ;
- `inverse-unique` : intrus dont l'égalité écrite était vraie, remplacé par la simplification par une matrice
  non nulle ;
- dépendances ajoutées pour interdire des ordres mal lisibles : `comparaison-series`, `bijective-reciproque`,
  `racine-facteur`, `lagrange`, `projecteur` (le format compact n'a pas de `blocs` : on y supplée par une
  dépendance entre les deux parties) ;
- `decomposition-unicite` (s ≥ 2), `dl-unicite` (cas p = 0), `projete-proche` (M dans le plan),
  `integrale-primitive` (énoncé restreint à f continue positive, théorème de l'aire cité), `loi-faible` (suite
  de variables), `aire-primitive` (extrémités), `bornes-atteintes` (⋆ : choix dénombrable signalé).
Laissé en l'état : intrus vrais dans un cas dégénéré non signalé (`k-succes` et `binome-denombrement` pour
k ≤ 1, `binome-recurrence` pour n = 0, `fermat` pour p = 2, `concentration` et `loi-faible-sup` pour n = 1,
`somme-entiers` pour n = 2) ; lettre P à double emploi dans `markov-transition` ; continuité d'une fonction
dérivable admise sans le dire dans `derivee-produit`.

**Trouver l'erreur (122 pièces relues).** Aucune ligne fautive mal placée. Corrigé :
- `extremum-cube` : la ligne 4 contenait une seconde faute indépendante (« croissante, donc minimum ») ;
  réécrite avec x³ > 0 pour x > 0 ;
- `ordre-complexes` : « ordre <em>total</em> » compatible (un ordre partiel compatible existe) ;
- `limite-supposee` : la ligne fautive affirme maintenant la convergence (la suite a bien une limite, +∞) ;
- `suite-fonction` : inégalités larges, la stricte n'étant pas justifiée ; `derivee` : justification de la
  ligne 4 ;
- une vingtaine de justifications de lignes postérieures à la faute citaient le numéro de la ligne fautive ou
  « les lignes 1 et 2 » : remplacées par « plus haut » ;
- phrases « à retenir » précisées : `inflexion`, `test-medical`, `racine-carree`, `infini-moins-infini`,
  `supplementaire-unique`, `strictement-croissante`.
Laissé en l'état : les renvois à « la ligne précédente » quand celle-ci est la fautive ; la parenthèse de
`rearrangement` sur le programme (à vérifier sur le texte officiel).

**Leçon de méthode.** Ne jamais écrire `open(f, 'w').write(patch(f))` : le fichier est vidé avant d'être lu
(arrivé une fois, réparé par `git checkout`). Calculer d'abord, écrire ensuite.

**Contrôles.** `outils/activites_raisonner.mjs` : « Aucun problème », ordres multiples relus. Navigateur : 153
démonstrations (sombre 375 px, clair 1280 px) et 122 erreurs affichées, aucune formule en erreur.

### 154. Parcours du jour : le compte est bon au niveau 2 en Maths Sup (12 nov. 2026)

Demande de l'auteur : le niveau 3, trop long pour un parcours quotidien, est laissé aux volontaires. Dans le
parcours, « Le compte est bon » est donc au niveau 1 en Première et au niveau 2 dans les trois autres classes
(`NIV_COMPTE` de `parcours.js` et la table de `compte-est-bon.js` : `sup: 1`). Le niveau 3 reste proposé dans
l'activité. Terminale et Maths Sup ont ainsi le même nombre du jour.

### 155. Dix calculs : neuf thèmes de calcul littéral (12 nov. 2026)

Demande de l'auteur (idée « calcul littéral chronométré »). Pas de nouvelle activité : neuf fabriques de plus
dans `serie-calculs.js`, soit 43 familles (Première 11, Terminale 9, Terminale + Maths expertes 14, Maths
Sup 9). Première : `developper` (produit de deux facteurs, carré, produit conjugué), `factoriser` (différence
de carrés, carré parfait, trinôme à racines entières, facteur commun), `simplifier` (quotient et carré de
monômes, quotient par x − b ou par un entier). Terminale : `deriver` (« Fonctions dérivées » : dix formes,
on choisit l'expression de f′ ; le thème existant est renommé « Dérivées en un point ») et `primitives` (neuf
formes, « sur ]0, +∞[ » quand il le faut). Maths Sup : `dl` (douze fonctions, ordre 2, 3 ou 4) et
`equivalents` (dix en 0, huit suites en +∞). Le parcours du jour les reçoit par le mélange de la classe.

**Écriture unique.** `poly(c)` écrit un polynôme à coefficients entiers d'une seule façon, `terme` et `dlS`
un monôme à coefficient rationnel réduit et un développement limité : deux réponses de même valeur ont donc la
même chaîne, et `question()` les confond. Les réponses fausses sont des erreurs nommables (double produit
oublié, signe, dérivée de la fonction intérieure oubliée, constante 1/a inversée, coefficient a au lieu de a²).

**Réponses longues.** Quand une réponse dépasse une dizaine de signes, la grille des réponses reçoit la classe
`longues` : une colonne sur téléphone, sans coupure de ligne dans la formule (les développements limités se
coupaient en trois lignes à 375 px).

**Contrôle.** Évaluateur numérique d'un sous-ensemble de LaTeX (script de passage, non versionné) : 27 408
questions tirées ; la bonne réponse est vérifiée par égalité numérique (développer, factoriser, simplifier),
par dérivation numérique (dériver, primitives), par (f − P)/xⁿ → 0 (développements limités) et par le rapport
→ 1 (équivalents), et aucune réponse fausse ne passe le même test. Zéro écart. `outils/activites_raisonner.mjs` :
« Aucun problème ». Navigateur : 47 séries (43 familles et 4 mélanges), sombre 375 px et clair 1280 px, aucune
formule en erreur, aucun débordement. Pas de relecture par un agent pour ce lot.

**Complément du même soir (demande de l'auteur) : dérivées et primitives en Maths Sup.** La classe n'avait que
« Dérivées en 0 » et « Intégrales usuelles », où l'on calcule un nombre. Deux thèmes de plus, `deriver3`
(« Fonctions dérivées », treize formes : arctan(ax), arcsin, arccos, x^x, a^x, tan, ch et sh, ln(cos x),
√(1 + x²), ln(x + √(1 + x²)), x²e^(−x), arctan(1/x)) et `primitives3` (« Primitives », treize formes, chacune
avec son intervalle : 1/(1 + x²), 1/(x² + a²), 1/√(1 − x²), tan, ln, x e^x, x cos x, ln x / x, 1/(x ln x), a^x,
sh(ax), 1/cos², x/√(1 + x²)). 45 familles en tout (Maths Sup : 11). Même contrôle numérique, étendu aux
fonctions circulaires réciproques et hyperboliques : 35 407 questions, zéro écart.
Seuil de la classe `longues` abaissé : (signes hors commandes) + 2 × (nombre de commandes LaTeX) > 7, après
contrôle au navigateur que plus aucune réponse ne se coupe sur deux lignes à 375 px (1 470 questions de toutes
les familles ; le test compte les rectangles de `.katex-html`).

### 156. Relecture indépendante rendue automatique ; relecture du calcul littéral (12 nov. 2026)

**Demande de l'auteur** : faire relire le calcul littéral par un agent indépendant, et que cette relecture soit
désormais automatique.

**Mécanisme.** `outils/activites_relectures.json` est le registre des relectures : pour chaque démonstration,
erreur, implication, contre-exemple (par identifiant) et chaque fabrique de « Dix calculs » (par
`classe/thème`), l'empreinte de son contenu au moment où un agent indépendant l'a relue.
`node outils/activites_raisonner.mjs` recalcule les empreintes et, pour toute pièce absente du registre
(« nouvelle ») ou dont l'empreinte a changé (« modifiée »), affiche « À FAIRE RELIRE PAR UN AGENT
INDÉPENDANT » et sort en erreur. Marche à suivre à chaque ajout ou retouche : (1) lancer l'outil, qui donne la
liste ; (2) lancer un agent en lecture seule sur ces pièces seulement, avec les consignes des relectures des
§152, §153 et de celle-ci (exactitude, unicité de la bonne réponse, domaines, niveau, écriture, test numérique
indépendant pour les calculs) ; (3) corriger ; (4) `node outils/activites_raisonner.mjs --relu`, qui inscrit
l'état corrigé ; (5) publier, en disant à l'auteur ce que le relecteur a trouvé. Limites : l'empreinte d'une
fabrique est celle de son code, pas des fonctions d'écriture qu'elle appelle (`question`, `poly`…) : les faire
relire quand on les touche. Une simple correction de coquille redemande une relecture ; c'est voulu. Le
registre initial (12 nov.) enregistre l'état publié après les relectures des §152, §153 et de ce paragraphe ;
les corrections qui ont suivi chaque rapport ont été faites par la conversation, sans second passage.
L'outil n'est pas appelé par `construire.sh` (fichier commun) : c'est à la conversation de le lancer.

**Relecture du calcul littéral** (neuf fabriques du §155 et de son complément ; 53 067 questions testées par
le relecteur avec mpmath, 86 lignes de table relues). Aucune bonne réponse fausse, aucune réponse fausse
juste. Corrigé : dérivée de √(ax + b) écrite avec une fraction non réduite quand a est pair (2/(2√u)) ;
« 1n » dans un énoncé d'équivalent ; réponses fausses éliminables par le seul domaine (arcsin sur ℝ) ou
toujours identiques (e^(1/n) − 1) ; « là où f est dérivable » ajouté aux énoncés de dérivées ; intervalle
inutile retiré pour 2x/(x² + b) ; les réponses fausses de réserve sont maintenant tirées au hasard
(`melanger(faux)`), toutes étant fausses (revérifié : 35 000 questions, trois passes, zéro écart). Laissé :
« 0 » proposé comme équivalent dans trois suites (confusion classique, voulue) ; notations `\dfrac{1}{2}x^2`
et `\dfrac{n^2}{2}` mêlées ; séries un peu répétitives dans les trois thèmes les plus courts (22 à 29 énoncés).

### 157. Le compte est bon : lien de retour au parcours affiché en clair (13 nov. 2026)

Signalé par l'auteur (capture sur téléphone) : après un compte réussi ouvert depuis le parcours, le message
montrait le code `<a href="#activites/parcours">…</a>` au lieu du lien. Cause : dans ce module, `ecrire(m, …)`
est appelé sans son troisième argument et pose du texte, alors que les autres activités passent `true`. Le
lien est maintenant un élément créé à part et ajouté au message. Le défaut avait échappé au contrôle du §151,
qui suivait le parcours sans aller jusqu'à la réussite du compte : le test résout désormais le tirage du jour
(recherche exhaustive dans le script), vérifie que le message ne contient ni `<a` ni `&lt;`, clique le lien et
contrôle le retour au parcours (375 px sombre, 1280 px clair). RÈGLE : tout message qui contient un lien se
vérifie affiché, dans le navigateur, jusqu'à l'état où le lien apparaît.

### 158. Dix calculs : un corrigé pour chaque calcul manqué (13 nov. 2026)

Demande de l'auteur (capture du bilan) : en cas d'erreur, donner le corrigé du calcul en plus de la bonne
réponse, pour que l'élève comprenne son erreur.

**Données.** Chaque question porte un champ `c`, le corrigé (HTML, formules en `<span class="kx">`). Dans
`serie-calculs.js`, la fabrique le dépose par `cor(texte)` juste avant `question(...)`, qui le joint à la
question et l'efface (`cor(...) && question(...)`) ; dans une table, c'est le dernier élément de la ligne.
Toute nouvelle fabrique doit faire de même : le contrôle du §151 ne vérifie pas encore la présence de `c`,
mais le test de passage le fait (0 question sans corrigé sur 35 000). Environ 200 gabarits de corrigé pour les
45 thèmes : règle citée, puis calcul avec les nombres de la question (« Δ = b² − 4ac = (−2)² − 4 × (−1) ×
(−1) = 4 − 4 = 0 »), ou formule de dérivation avec u et u′, ou développement usuel et substitution. Aides
d'écriture : `pl` (signe explicite), `prod`, `carreDe`, `corI` (puissances de i), `puissancesMod`
(congruences : théorème de Fermat si k = m − 1, sinon puissances successives arrêtées dès que l'une vaut 1 ou
−1 ; huit congruences au plus).

**Affichage.** `serie.js`, bilan : sous « Votre réponse · Réponse exacte », un bloc `.cor` « Corrigé. … »,
seulement pour les calculs manqués. Texte « Comment jouer » et catalogue complétés.

**Relecture indépendante (règle du §156).** Un agent a relu les corrigés des 45 thèmes (585 formes après
regroupement, 222 000 questions tirées, 19 517 égalités et 1 684 congruences recalculées, formules compilées
par KaTeX en mode strict) : aucune erreur mathématique. Corrigé d'après son rapport : « (1+x)^{1} » ; corrigé
tautologique de i² et i³ ; « (x)² » ; corrigés du carré et du produit conjugué qui ne menaient pas au résultat ;
produit de complexes sans les produits partiels ; dérivées de produits arrêtées avant la forme de la réponse ;
(1 + a/n)ⁿ ; coefficients binomiaux ; chaînes de congruences trop longues (jusqu'à onze) ; « 1 × » inutile.
Laissé : dénominateur commun b × d et non le plus petit (changerait aussi les réponses fausses) ; angles hors
du premier quadrant sans mention de la symétrie ; « ]0, +∞[ » avec une virgule en Terminale ; termes nuls
affichés (« 0² − … ») ; corrigés réduits à une formule. Les corrections faites après le rapport n'ont pas été
relues une seconde fois ; elles ont repassé les contrôles numériques (35 000 réponses, 34 000 égalités de
corrigés, toutes les congruences écrites) et le navigateur (147 séries jouées en se trompant, 1 096 corrigés
affichés, sombre 375 px et clair 1280 px, aucune formule en erreur, aucun débordement).

### 159. Au doigt : les zones manipulées ne font plus défiler la page ; taquin par glissement (13 nov. 2026)

**Demande de l'auteur (téléphone).** Déplacer un point ou un curseur faisait aussi défiler la page ; il demande
que le toucher dans les zones manipulées (graphes, curseurs, casse-têtes) ne déplace plus la page, et que le
taquin se joue par glissement.

**RÈGLE.** Toute zone que l'on manipule au doigt porte `touch-action: none` ; ce qui ne se manipule pas garde le
défilement. Mise en œuvre :
- figures : `glisser()` de `figures.js` pose `touch-action: none` sur la toile qu'elle rend déplaçable (une
  figure sans glissement, comme celle de la binomiale, garde `pan-y` et laisse défiler) ; prototypes : règles
  propres dans `derivee.js` (cv1, cv3t, cv3b, cv4t, cv4b) et `limite-suite.js` (cv1, cv2) ;
- curseurs et nombres à faire glisser : `commun.js`, `input[type="range"]` et `.scrub` ; `.scrub` devient
  `inline-block`, car `touch-action` ne s'applique pas à un élément en ligne (constaté au test) ;
- casse-têtes : `jeux.js`, `.jeu-plateau > * { touch-action: none !important }` (le plateau, pas la bande qui
  l'entoure : les marges défilent toujours ; `!important` parce que ponts et polyominos posaient `manipulation`).
Conséquence assumée : sur un petit écran, on fait défiler la page par le texte ou les marges, pas par la figure.

**Taquin.** Un glissement d'au moins 22 px sur le plateau (doigt, stylet ou souris), dans sa direction
dominante, pousse dans ce sens la pièce voisine de la case vide : même effet que la flèche du clavier
(`versLe(sens)`, commun aux deux). Le clic que le geste produirait est ignoré (drapeau remis à zéro au toucher
suivant ou après 350 ms). Texte « Comment jouer » complété.

**Erreur commise et corrigée avant publication.** Une variable `depart` déclarée deux fois empêchait le module
de se charger : la construction ne vérifie pas la syntaxe des modules. À faire après toute retouche d'un
module : `for f in activites/*.js; do cp $f /tmp/x.mjs; node --check /tmp/x.mjs; done`, puis ouvrir l'activité.

**Contrôles** (téléphone simulé, toucher réel par le protocole du navigateur) : taquin, six glissements, cinq
ou six coups joués selon la position, page immobile, toucher simple toujours actif ; glissement vertical de
120 px : 0 px de défilement sur figure déplaçable, curseur, nombre surligné, plateaux (Hanoï, polyominos, go),
environ 140 px sur le texte et sur la figure non manipulable. Trente activités passées en revue pour l'état
`touch-action` de leurs zones. Pas d'essai avec un vrai doigt.

### 160. Bouton « Haut » ; exploration « Asymptotes » (13 nov. 2026)

**Bouton « Haut » (demande de l'auteur : sur téléphone, il fallait tout remonter pour changer d'activité).**
`activitesHaut()` dans `gabarit.html`, avant `activitesMonter` : un bouton fixe en bas à droite
(`#activites-haut`, style `.activites-haut`), créé à la demande, visible dans toute la rubrique dès que l'on a
défilé de plus de 500 px. Attention : selon la largeur, c'est la fenêtre (téléphone) ou le cadre `#rubrique`
(ordinateur) qui défile ; le bouton lit les deux positions, écoute `scroll` en capture sur le document, et
remonte les deux. Après le clic, le focus va à l'onglet courant. Défilement doux, sauf si l'utilisateur a
demandé moins de mouvement. Vérifié sur téléphone simulé et à 1280 px ; absent des autres rubriques.

**`asymptotes`** (Terminale, Maths Sup ; analyse ; demande de l'auteur). Choix de la classe en tête (par défaut
celle du parcours du jour) : en Terminale, seule la première figure est affichée ; en Maths Sup, la seconde
aussi, avec la proposition et sa démonstration. Chaque figure : quatre familles, coefficients par pas de 0,05
gardés en vingtièmes entiers, point M déplaçable, fenêtre ± 6, 12, 30 ou 100, lectures des limites, phrase de
verdict, tableau de valeurs (±10, ±100, ±1 000, et près de l'asymptote verticale).
- Horizontales et verticales : (ax + b)/(x − c) (cas ac + b = 0 : droite privée d'un point) ; a + b e⁻ˣ (un seul
  côté) ; a + b ln(x − c) (verticale seule) ; a + b sin x / x (courbe qui coupe son asymptote ; pas de verticale
  en 0).
- Obliques : (ax² + bx + c)/(x − d) (division, reste r = ad² + bd + c ; a = 0 : horizontale ; r = 0 : droite) ;
  √(x² + bx + c) (deux asymptotes y = ±(x + b/2), q = c − b²/4) ; ax + b ln x (branche parabolique, pas
  d'asymptote) ; ax + b + c e⁻ˣ (asymptote en +∞ seulement).
Tests de nature sur les entiers : Kn = AC + 20B = 400(ac + b) ; Rn = AD² + 20BD + 400C = 8 000 r ;
Dn = 80C − B² = 400(4c − b²), donc q = Dn/1 600. L'écart à l'asymptote vient de sa formule (k/(x − c),
b e⁻ˣ, r/(x − d), q/(f + |x + b/2|)…), pas d'une soustraction en machine, qui s'annulait à tort. Tracé :
`courbe()` s'arrête un pas avant une asymptote verticale ou une extrémité du domaine ; des « raccords »
(pas divisé par deux, quarante fois) prolongent la courbe jusqu'au bord. Image d'aperçu fabriquée
(MEMO_atlas.md §0, point 9 ; les polices s'installent par `npm install @fontsource/spectral
@fontsource/ibm-plex-sans` dans un dossier, que l'on passe à l'outil, sans `node_modules` au bout).

**Erreur trouvée à l'œil avant relecture** : q affiché quatre fois trop grand (division par 400 au lieu de
1 600). **Relecture indépendante (règle permanente)** : 450 496 jeux de coefficients confrontés numériquement,
asymptotes, limites, signes et tests entiers exacts. Corrigé d'après le rapport : q arrondi mais présenté comme
une égalité ; « |x + 0| » ; « au-dessous de ses deux asymptotes » faux quand q < 0 (chaque branche est sous la
sienne) ; « pas d'asymptote » pour « pas d'asymptote verticale » dans le deuxième piège ; renvoi au chapitre
ma-08, qui ne traite pas les branches infinies (c'est ma-05) ; hypothèses de domaine dans les définitions ;
vocabulaire du cours (branche parabolique) ; fonctions constantes ou affines (leur propre asymptote) ;
raccords du tracé ; libellés de tableau en double ; écriture des très grands et très petits nombres. Les
corrections n'ont pas été relues une seconde fois. Non vérifié : la formulation du programme officiel de MPSI.

**Asymptotes : figure qui sautait de quelques pixels en boucle (signalé par l'auteur, corrigé le 13 nov.).**
Cause : à chaque rendu, `ecrire(el, K(formule), true)` réécrivait la ligne de formule au-dessus de la figure.
Le site compose ensuite cette formule (KaTeX), ce qui change son HTML (donc `ecrire` la croit différente au
rendu suivant) et sa hauteur ; or la scène suit la taille de l'activité (`ResizeObserver`) et relance un rendu :
boucle sans fin, 158 réécritures en deux secondes, figure alternant entre deux positions distantes de 16 px.
Correction : la formule n'est réécrite que si son LaTeX a changé (mémorisé dans `data-tex`), et sa ligne a une
hauteur réservée. **RÈGLE : dans une fonction de rendu d'une scène, ne jamais passer une formule `kx` à
`ecrire()`** ; comparer le LaTeX source. Le défaut avait échappé aux contrôles, qui ne regardaient pas la page
au repos : nouveau test de stabilité (position des toiles relevée sur 90 images, modifications du DOM comptées,
sans rien toucher), passé sur les 28 activités à figures à 1 600 et 390 px, toutes stables.

Explorations : vingt-neuf. Jeux et casse-têtes : seize. Calcul mental : deux activités. Raisonner : quatre.
Parcours du jour : une.

## 161. Bac à sable Python (13 novembre 2026)

À la demande de l'auteur, relayée par la conversation Cours, la rubrique reçoit l'activité `bac-a-sable` : l'atelier Python du site, seul et sans exercice, suivi d'une présentation de Python et de son histoire. Elle n'a pas de groupe et forme donc son propre intercalaire, « Python », à la teinte nouvelle `python` (`[data-teinte="python"]`, bleu `--c-nb`, celui de l'éditeur de l'atelier). Le catalogue porte `cours: [py-01]` (autorisé par la conversation Cours) et aucun nœud de l'édifice, faute de nœud qui s'y rapporte.

Le module `activites/bac-a-sable.js` n'importe `/python/atelier.js` que dans `monter` ; il appelle `monterAtelier(hote, { wid: 'activites/bac-a-sable', nom: 'essai.py', code, retour: "Revenir à l'exemple", disposition: 'cote' })` et, en quittant l'activité, arrête un programme encore en cours. L'option `disposition: 'cote'` a été ajoutée à `python/atelier.js` (domaine Cours, avec son accord, noté dans `MEMO_atlas_cours.md` §47) : une classe `cote` sur `.atelier` et un bloc `@media (min-width: 721px)` ; rien d'autre n'est touché, et la disposition par défaut est identique (géométrie relevée sur `#exercices/feuille/f-py-01`, ordinateur et téléphone).

Le texte de présentation est vérifié sur des sources premières, citées en fin de page : FAQ générale et « History and License » de la documentation de Python (vacances de Noël 1989, CWI, ABC, Amoeba, publication de février 1991, version 0.9.0, CNRI en 1995, Python 2.0 en 2000, PSF en 2001, origine du nom), page de Python 3.0 (3 décembre 2008), « Sunsetting Python 2 » (1er janvier 2020), PEP 13 (retrait de juillet 2018, conseil de cinq membres), PEP 20 (Tim Peters, 2004), circulaire n° 2017-082 et BO spécial n° 1 du 22 janvier 2019. Deux citations seulement, courtes et sourcées : « short, unique, and slightly mysterious » (FAQ) et « Readability counts » (PEP 20).

Point signalé à l'auteur pour la conversation Cours : le cours py-01 (section 1.1.2) écrit que Python est « depuis 2009 » le langage du lycée ; 2009 est l'année d'entrée de l'algorithmique en Seconde, sans langage imposé, et Python n'est désigné qu'à partir de 2017 (document d'accompagnement) puis 2019 (programmes). L'activité donne la chronologie exacte ; le cours n'a pas été modifié.

Essai réel (Playwright, 1280 et 1600 px, 390 et 375 px, clair et sombre) : exécution de l'exemple, programme à deux `input()`, débogage pas à pas, boucle infinie arrêtée, `import this`, instruction dans la console, sortie longue qui défile ; aucun débordement horizontal, police de 16 px sur téléphone. Le texte n'étant pas un contenu mathématique, il n'a pas été soumis à l'agent relecteur.

## 162. Niveau Seconde : Raisonner, Dix calculs, Parcours du jour (13 novembre 2026)

**Demande de l'auteur** : un niveau Seconde pour les quatre activités de « Raisonner » (presque autant de pièces qu'en Première) et pour « Dix calculs », afin que le parcours du jour existe en Seconde.

**Niveau.** `seconde` est ajouté en tête de `NIVEAUX` (`raisonner.js`), de `NIVEAUX_PARCOURS` et de `NIVEAUX_DE` (`jour.js`), des listes `niveaux` du catalogue, et aux tables du « Compte est bon » (niveau 1 en Seconde : `parcours.js`, `compte-est-bon.js`). Dans `gabarit.html`, la pastille du parcours (`majParcours`, domaine À propos) a reçu la clé `seconde: 0` dans `NIV_COMPTE`, sans quoi elle ignorait la classe : modification locale d'une ligne, signalée à l'auteur pour ce domaine.

**Pièces** (identifiants préfixés `sec-`, renvois aux chapitres s-01 à s-11). `ordonner-seconde.js` : 15 démonstrations (un tiers n'est pas décimal, carré d'un impair, somme de deux multiples, racine d'un produit, racine d'une somme, variations du carré, de l'inverse et d'une fonction affine, colinéarité et déterminant, projeté orthogonal, cos² + sin² = 1, x³ < x² < x, probabilité d'une réunion, moyenne et transformation affine, évolution réciproque) ; l'irrationalité de √2, rangée en Première, porte `aussi: ['seconde']`. `erreur-seconde.js` : 16 raisonnements. `contre-exemple-pieces.js` : 14 énoncés. `implication-pieces.js` : 18 couples. Totaux : 168 démonstrations, 138 erreurs, 95 contre-exemples, 125 implications.

**Dix calculs** : `FAMILLES.seconde`, douze thèmes. Repris : carrés, sommes de fractions, puissances, développer, pourcentages ; `factoriserS` (la fabrique `factoriser` accepte un type et la Seconde n'a pas le trinôme par somme et produit) ; nouveaux, avec corrigé : `equationsS`, `inequationsS` (les signes < et > sont écrits `&lt;`, `&gt;` dans les formules), `racinesS`, `affinesS`, `reperageS`, `moyennesS`. 57 familles au total.

**Relecture indépendante (règle permanente).** Un agent en lecture seule a relu les 63 pièces et tiré 360 000 questions (analyseur LaTeX indépendant, 540 000 égalités de corrigés) : aucune erreur mathématique, aucune question à zéro ou plusieurs bonnes réponses. Corrigé d'après son rapport : réponse fausse « 4.5 » écrite avec un point (√3 × √27) ; mot « soit » composé en mode mathématique dans le corrigé du vecteur ; intrus de `sec-carre-croissante` vrai dans le cadre et seulement mal justifié, remplacé par une phrase fausse ; factorisation hors de portée d'un élève de Seconde dans l'explication de `sec-produit-quatre`, assortie d'une vérification ; renvois des fonctions affines vers s-09 ; renvoi retiré pour deux pièces d'arithmétique que s-01 ne traite pas ; réponses fausses à radicande non réduit, éliminables sans calcul ; « x = 5 : x = 5 » dans un corrigé d'équation ; forme factorisée finale ajoutée aux corrigés de `factoriser` (Première comprise) ; deux phrases « à retenir ». Laissé : mêmes exemples numériques dans plusieurs activités (A(0 ; 0), B(4 ; 0), I(2 ; 3) ; −3 < 2) ; identifiants identiques d'un fichier à l'autre ; corrigé des fractions au dénominateur produit ; quinze énoncés seulement dans « Carrés ». Les corrections n'ont pas été relues une seconde fois ; registre mis à jour par `--relu`.

**Contrôles.** Construction sans erreur ; navigateur, sombre 375 px et clair 1280 px : les 64 pièces affichées sous le filtre Seconde, 130 questions jouées dans les treize réglages de « Dix calculs », parcours de Seconde affiché, aucune formule en erreur, aucun débordement, aucune réponse coupée sur deux lignes.


**Deux retouches du même jour (demandes de l'auteur).** Bac à sable Python : le texte sous l'atelier était limité à 78 caractères de large ; il remplit maintenant la page, comme dans les autres activités (règle du §123). Vignette du parcours du jour : trois des six cercles étaient posés à vue, à côté de la courbe en pointillés ; ils sont maintenant aux points calculés de la courbe de Bézier, (16 ; 54), (48 ; 20), (64 ; 37), (80 ; 54), (95,25 ; 40), (106 ; 20), et les cercles vides ont un fond opaque pour que les pointillés ne les traversent pas. RÈGLE rappelée : dans une vignette aussi, tout point annoncé sur une courbe se calcule.

**Images d'aperçu et couleurs (question de l'auteur, 13 nov.).** L'empreinte d'une image d'aperçu porte le NOM de la variable de couleur et la vignette, pas la valeur de la couleur : changer la vignette ou la teinte d'une activité (son nom) fait refaire l'image, mais changer la valeur d'une variable du gabarit (comme `--activites-raison`, passé du rouge à l'or) ne la fait pas refaire ; il faut alors `node identite/fabriquer-apercus-pages.mjs <polices> --tout` (domaine À propos). État vérifié à l'œil le 13 nov. : parcours en rouge avec la nouvelle vignette, les quatre activités de Raisonner en or, Dix calculs en indigo (toutes refaites ce jour-là, leur niveau ayant changé). La teinte `python` manquait à la table de `lecture-activites.mjs` (aperçu olive) : ajoutée (`python: 'c-nb'`). Toute nouvelle teinte du catalogue doit y être inscrite.

**Noms de pièces sans signe √ (signalé par l'auteur, 13 nov.).** Dans la liste déroulante ouverte, que le navigateur dessine avec une police du système, le signe √ s'affichait comme une barre oblique décalée. Les deux noms concernés sont écrits en toutes lettres : « Irrationalité de la racine carrée de 2 » (`racine2`) et « Racine carrée de x² égale à x » (`sec-racine-carre`). RÈGLE : dans le champ `nom` d'une pièce, qui n'est pas composé par KaTeX, pas de signe mathématique rare (√, ∑, ∫…) ; les exposants ², ³ et les signes <, >, =, ∞ s'affichent bien. Seuls ces deux libellés ayant changé (vérifié par `git diff`), le registre des relectures a été remis à jour sans nouvelle relecture par un agent.

### 163. Vignettes : points recalculés sur les courbes (13 nov. 2026)

Signalé par l'auteur sur téléphone : dans plusieurs vignettes, les points n'étaient pas sur leur courbe (tangentes des accroissements finis et de la convexité, racine de gauche de « Racines et coefficients »), et la flèche de Monty Hall, collée au bord du cadre, était illisible. Toutes les vignettes du catalogue ont été passées en revue par un contrôle de passage (navigateur : distance de chaque point à chaque tracé de sa vignette, puis planche de toutes les vignettes relue à l'œil). Corrigées, chaque position venant du calcul sur la courbe de Bézier : `accroissements` (courbe redessinée, corde entre deux points de la courbe, tangente au point où la dérivée est parallèle à la corde), `convexite` (corde et tangente recalculées), `racines` (racine de gauche en 20,4), `dichotomie` (zéro en 72,1), `suites` (deux termes de la suite géométrique), `nombre-e` (point de contact sur l'axe des ordonnées et tangente de vraie pente), `anniversaires`, `asymptotes`, et `monty-hall` (flèche courbe d'une porte à l'autre). Les images de partage correspondantes ont été refaites. RÈGLE : une vignette suit la règle « calculer, jamais estimer » comme une figure ; tout point posé sur une courbe, toute tangente et toute intersection se calculent.

### 164. Parcours du jour : bouton « Étape suivante » (15 nov. 2026)

Demande de l'auteur : après une étape réussie, passer directement à l'étape suivante du parcours plutôt que de revenir à sa page pour la choisir. `jour.js` : `etapeSuivante(courante)` rend la prochaine étape non faite dans l'ordre du parcours (liste `SUITE`, en repartant du début après la sixième ; l'étape courante est tenue pour faite), et `suiteParcours(courante)` rend le HTML du message : le bouton « Étape suivante : … → » (`a.pc-suite[data-suite]`, style dans `commun.js`, sur toute la largeur au téléphone), ou « Parcours du jour terminé. » s'il ne reste rien, suivi du lien « Revenir au parcours du jour », conservé. Un écouteur unique sur le document (posé par `jour.js`) dépose la demande `atlas-parcours-ouvrir` au clic, de sorte que l'activité suivante s'ouvre réglée sur la classe et la pièce du jour, comme depuis la page du parcours. Les six activités appellent `suiteParcours('<id>')` là où elles écrivaient `lienParcours` ; « Le compte est bon », dont le message est du texte, l'insère dans un `<span>`. `compteFait` et `NIV_COMPTE` existent maintenant dans `jour.js` (et encore dans `parcours.js` : à tenir d'accord si l'on change les niveaux du compte). Si l'ordre ou la liste des étapes change, mettre à jour `SUITE` et `ETAPES` ensemble. Vérifié dans le navigateur (390 px sombre, 1280 px clair) : erreur → contre-exemple → implication → compte est bon, dix calculs → démonstration, compte est bon résolu → dix calculs réglé sur la classe ; chaque étape est marquée faite, aucun débordement.

### 165. Une page de lecture et un aperçu par groupe d'activités (17 nov. 2026)

Demande de l'auteur, relayée par le domaine À propos – apparence. « Partager » depuis un groupe donnait `#activites/<groupe>`, dont l'aperçu en messagerie était celui de l'accueil, puisque ce qui suit le « # » n'est pas transmis au serveur. `lecture-activites.mjs` écrit maintenant une page `/activites/<groupe>/` pour chaque groupe non vide (aujourd'hui explorations, casse-tetes, calcul, raisonner) : titre « ATLAS – Activités : <groupe> », introduction du groupe, liste de ses activités avec leur niveau et un lien vers leur page, fil « Activités › <groupe> », ancre `activites/<groupe>`, aperçu `activites/groupe-<groupe>` (sur-titre « Activités », nombre d'activités, couleur du groupe par la même table que pour une activité, olive par défaut). La page `/activites/` renvoie à ces pages par ses titres de groupes. Les activités sans groupe (parcours, atelier, bac à sable) avaient déjà leur page et leur aperçu : rien n'a changé pour elles. La construction échoue si un identifiant de groupe est aussi celui d'une activité (même adresse) ; aucune collision aujourd'hui. Dans `gabarit.html`, `adressePartage()` (domaine À propos, modification autorisée et notée dans MEMO_atlas_apropos.md §84) rend `activites/<ch>/` quand `ch` est une activité ou le groupe d'au moins une activité. Vérifié : pour les quatre groupes et les trois activités sans groupe, l'adresse donnée par « Partager » existe, son bouton « Ouvrir dans l'atlas » ramène à la même vue, et `og:image` désigne la bonne image. Un groupe futur reçoit sa page d'office ; il faut seulement fabriquer son image (MEMO_atlas.md §0, point 9) et, s'il a une teinte nouvelle, l'inscrire dans la table `COUL`.


### 166. Dix calculs : thèmes étoffés et vingt-six thèmes nouveaux (17 nov. 2026)

**Demande de l'auteur**, qui trouvait les calculs peu variés ; propositions discutées avec lui, puis validées avec une condition : **tout doit se faire de tête** (petits nombres, deux étapes au plus). Ont été écartés pour cette raison : inéquations du second degré, forme canonique, équation d'une tangente, intégration par parties, puissances de matrices générales, éléments simples, linéarisation, déterminants 3 × 3 généraux.

**Code.** Tout est dans `serie-calculs.js`, bloc « Compléments du 17 novembre 2026 », placé avant `FAMILLES`. Aides nouvelles : `Q(q, bon, faux, corrigé)`, `un(...fabriques)`, `TX`, `et`, `pz` (paire de solutions rangée, `null` si les deux sont égales), `pct`, `frpi` (multiple de π réduit), `rac`, `kr`, `FR`, `FS`, `d10`, `d100`, `frP`/`d10P`/`d100P` (candidat écarté s'il n'est pas dans ]0 ; 1[), `racP` (racine écartée si elle se simplifie), `sans` (retire les `null`), `cos12`/`sin12`/`alg12` (valeurs exactes des multiples de π/12), `M2`, `C2`, `M3`. Dans une formule, les signes < et > s'écrivent `&lt;`, `&gt;`. 88 thèmes en tout : Seconde 18, Première 17, Terminale 14, Terminale + Maths expertes 22, Maths Sup 17.

**A. Thèmes étoffés.** `carresA` (« Carrés, cubes et produits » : carrés de 11 à 31, cubes de 2 à 10, produits (a − b)(a + b)) en Seconde et Première ; `sommesT` (entiers, géométriques de raison 2, 3 et ½, blocs d'entiers consécutifs, impairs, pairs) ; `binomiauxT` (n jusqu'à 10, symétrie, relation de Pascal) ; `trigoP` (tout multiple de π/6, π/4, π/3, π/2 entre −2π et 4π, parité, périodicité, π ± x) ; `integralesS3` (ancienne table et cinq formes à paramètre) ; paramètres élargis dans `deriver3`, `primitives3` (a de 2 à 9) et `dl` (a de 2 à 6, c de 3 à 9).

**B. Thèmes nouveaux.** Seconde : `fractionsProdS`, `racinesCalcS`, `equationsCarreS`, `evolutionsS`, `colineariteS`, `probasS`. Première : `racinesTrinomeP`, `deriverP`, `exponentielleP`, `sommesSuitesP`, `scalaireP`, `conditionnellesP`. Terminale : `equationsLnExpT`, `equadiffT`, `limitesSuitesT`, `denombrementT`, `esperanceT`. Maths expertes : `moduleArgE`, `secondDegreC`, `matricesE`. Maths Sup : `trigoSup`, `racinesUniteS`, `polynomesSup`, `algebreLineaireS`, `seriesSup`, `probasSup`.

**Relecture indépendante (règle permanente), par deux agents en lecture seule.** Lot lycée (15 familles, 675 000 questions) et lot Terminale à Maths Sup (20 familles, 400 000 questions, 302 000 égalités de corrigés, test de mutation) : aucune bonne réponse fausse, aucune question à zéro ou plusieurs bonnes réponses, aucun corrigé numériquement faux, toutes les tables exactes. Corrigé d'après leurs rapports :
- deux énoncés mal formés : « 1 + 3 + 9 + … + 3² » (les points de suspension ne cachaient rien ; la raison 3 est maintenant écrite en entier) et « Que vaut j² ? » de réponse j² ;
- calcul mental : probabilités totales ramenées à P(A) = 0,5 ; √112 retiré ; taux réciproques de +150 % et −60 % retirés ; variance de la loi uniforme retirée (formule non exigible, calcul trop long) ;
- réponses fausses éliminables sans calcul : probabilités hors de ]0 ; 1[, baisses de plus de 100 %, variances négatives, cosinus supérieurs à 1, paires « a et a », racines et fractions non simplifiées ;
- énoncés précisés : repère orthonormé pour le déterminant, composition du jeu de 32 cartes, « les répétitions étant permises » pour les codes, « celui des arguments qui appartient à ]−π ; π] », det(−A) ;
- programme : la formule (u²)′ = 2u′u, hors programme de Première, est remplacée par la dérivée de x ↦ g(ax + b) ; la convergence de la série de terme (−1)ⁿ/n, d'abord « admise ici », est justifiée par un calcul de première année (somme partielle écrite comme une intégrale) ; « développement en série » remplacé par « série exponentielle » ;
- doublon : ∫₀¹ xⁿ dx existait sous deux écritures dans les intégrales de Maths Sup ;
- rédaction : accords (« une seule boule est favorable », « quel est l'inverse »), « 1x », dénominateurs 1, étapes redondantes, événements nommés, racines « carrées, cubiques… » de l'unité, corrigés des fonctions réciproques et du reste d'une division.
Laissé : angles π ± x en Première (hors de la lettre du programme, lus sur le cercle) ; anagrammes à lettres répétées en Terminale ; trace d'une matrice, définie dans l'énoncé ; rang 0 et multiplicité 4 toujours proposés ; thèmes encore courts (`carres` 45 énoncés, `primitives` et `deriver` de Maths Sup, `sommes` et `limites` de Maths Sup, non retouchés). Le programme officiel de MPSI n'a pas été rouvert par le relecteur : points de programme de Maths Sup à confirmer. Les corrections n'ont pas été relues une seconde fois.

**Affichage.** Les réponses en texte long débordaient du bouton sur téléphone (nature d'une série) : libellés raccourcis (« semi-convergente », définie dans l'énoncé ; « divergente, avec uₙ → 0 »). Le contrôle par navigateur vérifie désormais que chaque formule tient dans son bouton. Sweep final : 93 séries (88 thèmes et 5 mélanges), 930 questions, à 375 px sombre et 1280 px clair, aucune formule en erreur, aucun débordement, aucune réponse coupée ou sortant de son bouton.


### 167. Quatre explorations : vecteurs, droites, probabilités conditionnelles, suites de fonctions (18 nov. 2026)

**Demande de l'auteur**, sur une liste de douze propositions : il a validé les propositions 2, 3, 5 et 6, et demandé un prototype de la 12 (voir §168). Explorations : trente-trois.

**`vecteurs`** (Seconde ; cours `s-10` ; nœuds `v-espace`, `v-combinaisons`). Trois figures : translation d'un triangle, somme bout à bout avec le parallélogramme, produit par un nombre et colinéarité. Coordonnées en vingtièmes entiers : déterminant exact. Le critère de colinéarité est **démontré dans la page**, dans les deux sens : le chapitre `s-10` l'énonce sans le démontrer (constat du relecteur, à signaler à la conversation Cours). L'inégalité triangulaire est « admise ici ».

**`droites`** (Seconde, Première ; cours `s-08`, `s-10` ; nœud `v-det`). Six curseurs, cinq exemples, méthode par combinaison déroulée avec les coefficients choisis. D, Nx, Ny exacts en 1/400. Écriture de la solution : fraction si le dénominateur réduit est au plus 20, décimale exacte s'il divise 10⁴, sinon « ≈ ». Cas dégénérés (a = b = 0) traités séparément pour chaque équation. La page écrit ax + by = c, et dit que le cours écrit ax + by + c = 0.

**`conditionnelles`** (Seconde, Première, Terminale ; cours `p-05`, `t-02` ; nœuds `p-espace`, `p-independance`). Trois probabilités en centièmes entiers ; arbre, arbre retourné, tableau sur 10 000, carré des aires. Bords P(A) = 0 ou 1 et P(B) = 0 ou 1 : branches marquées d'un tiret, P(B) donnée sans la formule des probabilités totales.

**`suites-fonctions`** (niveau nouveau du catalogue : `spe`, « Maths Spé » ; cours `mp-08` ; nœud `fc-uniforme`). Six suites ; bande **fermée** de demi-largeur ε autour de la limite ; la borne supérieure de |fₙ − f| et les intégrales viennent de formules fermées, jamais du tracé. Continuité d'une limite uniforme : « admis ici », renvoi au cours ; échange limite-intégrale démontré.

**Programmes de lycée de 2026.** Les programmes de Seconde et de Première parus au BO n° 14 du 2 avril 2026 s'appliquent depuis la rentrée 2026 (Terminale : rentrée 2027). Conséquences ici : en Seconde, seul le point d'intersection de deux droites sécantes données par leur équation réduite est exigible (d'où « Seconde, Première » et une phrase d'avertissement dans `droites`) ; les probabilités conditionnelles et les arbres pondérés entrent en Seconde (d'où la Seconde dans `conditionnelles`). Le détail du programme a été lu sur des présentations académiques (Normandie, Bordeaux), non sur l'annexe du BO. **À faire** : relire les niveaux des autres activités, et prévenir la conversation Cours.

**Relecture indépendante (règle permanente)**, par un agent en lecture seule, avant publication. Corrigé d'après son rapport : affirmation fausse « le cours démontre le critère de colinéarité » (preuve ajoutée) ; « 1,12 + 5,71 = 6,82 » entre arrondis et « 3,26, strictement moins que 3,26 » (signes ≈, décimales ajoutées tant que deux longueurs distinctes s'écrivent pareil) ; « x = ≈ 0,952 » ; « limite : 0 » sous l'intégrale de la bosse haute, qui se lisait à contresens ; « à tout rang » faux pour la bosse haute ; bande tantôt ouverte, tantôt fermée ; existence de la solution non vérifiée dans la preuve des formules ; cas D = 0 démontré par la colinéarité ; équations dégénérées ; égalité de l'inégalité triangulaire quand un vecteur est nul ; k = 0 ; exemple « sécantes » qui était aussi perpendiculaire ; formule dite de Bayes, nom non exigible ; accords au singulier ; libellés et hypothèses (« à valeurs réelles », « sur [a, b] », « a de ]0, 1[ »). Laissé : dans `vecteurs`, l'image du triangle peut sortir de la fenêtre aux valeurs extrêmes ; intitulés des liens vers l'édifice pris sur l'étiquette du nœud, comme ailleurs dans la rubrique. Les corrections n'ont pas été relues une seconde fois.

### 168. Prototype NON PUBLIÉ : « Compléter la démonstration » (18 nov. 2026)

Demande de l'auteur (proposition 12). Source : `outils/activites_prototypes/completer.js` ; page autonome fabriquée par `page_autonome.py` après installation provisoire dans `activites/` et dans le catalogue, puis retrait. Une démonstration écrite en entier, avec des trous (justification, calcul, conclusion) ; à chaque trou, quatre propositions mélangées, une seule bonne ; une mauvaise est écartée avec son explication (fausse, vraie mais hors de propos, ou circulaire) et l'on choisit encore. Trois pièces d'essai, **non relues par un second agent** : carré d'un entier impair (Seconde), suite majorée par récurrence (Terminale), suite convergente bornée (Maths Sup). Pour publier : relecture indépendante, registre `activites_relectures.json`, filtres de niveau et mémoire de `raisonner.js`, parcours du jour, liens de cours par pièce.

### 169. Palette « parchemin » : vérification de la rubrique et retouches de couleur (28 nov. 2026)

Demande de l'auteur après la palette publiée par « À propos – apparence » (MEMO_atlas_apropos.md §97). Vérifié en clair et en sombre, à 1280 et 375 px : page de la rubrique, quatre groupes, Parcours du jour et dix activités témoins ; tout passe par les variables et a suivi. Aucun gris bleuté de l'ancienne palette dans `activites/`, dans les styles de la rubrique ni dans les vignettes.

**Retouches validées par l'auteur.** Échiquiers du cavalier et des dominos : les deux gris froids fixes deviennent deux tons chauds, toujours fixes pour que « claire » et « foncée » gardent leur sens en sombre (case claire #e8dfcc, case foncée #a89a80, chiffres #231911, liseré des dominos #fbf7ee). Contraste du texte coloré sur le papier clair (#f2ecdd), ramené à 4,5:1 au moins : or de Raisonner `--activites-raison` #8f6b00 → #886600 (gabarit) ; orange des figures `--sec` et `--free` #ad5900 → #a65500 ; bleu des mesures `--mark`, qui ne suit plus `--c-nb` en clair : #006ebc (`commun.js` ; en sombre il reste `--c-nb`).

**Laissé.** Surlignage bleu des nombres à faire glisser (`--hl`, 9,5:1) ; plateau de go, palettes du coloriage et des polyominos (couleurs d'objets) ; blancs sur aplats. L'olive de la rubrique (`--c-ord` #6a7d00 : 3,92 sur le papier, 4,32 sur la surface) appartient à la palette commune : signalée à « À propos », non modifiée ; aucun texte olive dans les styles de la rubrique. Aucune image d'aperçu refaite.

RÈGLE : toute teinte employée pour du texte dans une activité se contrôle sur `--papier` et sur `--surface`, en clair (4,5:1) ; une couleur fixe se choisit dans les tons chauds.

### 170. Audit du 29 novembre 2026 : corrections (29 nov. 2026)

**Origine.** Message et annexe de la conversation « Audit ATLAS » (lecture seule), lots R1 à R7, C1-C2, E1 à E5, J1 à J4, P, contre-vérifications CV1 et CV2 ; trois décisions de l'auteur. Les contrôles écrits à cette occasion sont dans `outils/activites_controles/` (balayages par navigateur ; `atelier_constructions.js` se lance sous Node sur le moteur extrait d'`atelier.js`).

**Bloquants.**
- *Accroissements finis* : les points c ne sont plus cherchés par échantillonnage et dichotomie, mais par résolution exacte de f′(c) = pente (racine carrée, quotient, arc cosinus), puis restriction à ]a ; b[. Plus de point fantôme pour |x| sur [−t ; t], plus de racine manquée près d'une borne pour le sinus. Balayage : 828 réglages de |x|, 400 du sinus, 288 des deux autres, zéro écart avec le calcul exact.
- *Atelier* : (1) les prédicats stricts, dont les garde-fous sont des longueurs absolues, sont évalués sur la figure agrandie 4 096 fois (`agrandie`) : une figure juste mais petite ou aplatie n'est plus un « contre-exemple », une figure fausse le reste (tolérances relatives) ; (2) l'amplitude des déplacements est proportionnée à la taille de la figure (`ampli`) ; (3) cause principale des refus sur téléphone, trouvée en testant : le rang d'une intersection droite-cercle s'échangeait quand la figure se retournait ; un point d'intersection créé alors que l'autre intersection est un point existant porte désormais le champ `autre` et reste « l'autre point » (`avecAutre`, `evalOne`) ; (4) garde-fou du parallélogramme aplati ramené à 10⁻⁹. Contrôle : dix-sept défis construits correctement, à trois échelles, 19 200 vérifications, aucun refus (avant : 232 sur 300 pour le symétrique sur téléphone) ; 600 figures fausses posées à vue, aucune acceptée. Non couverts par ce contrôle : pentagone, ellipse.
- *Partage d'or* : seul le point M tel que AM = AB/φ est accepté. *Carré* : diagonales non nulles exigées. *Maison* : contrainte nouvelle `opp` (E et A de part et d'autre de (DC)).

**Décisions de l'auteur.**
1. *Hors programme* : le niveau est gardé, une mention « Pour aller plus loin » (classe `.plus-loin` de `commun.js`) dit ce qui dépasse le programme : loi normale et De Moivre-Laplace (binomiale), valeurs propres (matrice), relations du degré 3 (racines), limite 1/e et majoration du reste (dérangements, « admis ici »), critère |f′(ℓ)| < 1 (toile d'araignée, « admis ici » avec l'idée de la preuve), théorème d'Euler sur les graphes (trois pièces de Maths expertes), ℤ/nℤ (`zn-corps`, implication et erreur). Ajouté dans le même esprit : nombre e (a^x, ln a, factorielles : Terminale).
2. *Arithmétique de Seconde* : renvois `cours` retirés de `sec-carre-impair` et `sec-somme-multiples`.
3. *Parcours du jour* : « Dix calculs » n'est validé que pour une série lancée depuis le parcours (mélange de la classe) et à partir de 7 réponses justes ; la démonstration demande au moins un intrus ; « Étape suivante » ne s'affiche que si l'étape est réellement validée (implication comprise). Textes du parcours et du catalogue mis à jour.

**Verdicts corrigés** (chacun rebalayé contre le calcul exact) : suites (premier rang à partir duquel vₙ > uₙ pour toujours, par comparaison exacte en entiers ; très petits termes en écriture scientifique) ; Taylor (1/(1 − x) en x = −1 : écart ±1/2) ; nombre e ((1 + 1/n)ⁿ par `exp(n·log1p(1/n))`, reste de la série sommé directement) ; toile d'araignée (a = 1 : « tous les réels ») ; Euler (1 + kh = −1 : oscillation entre 1 et −1) ; Monty Hall (p = 0 ou 1 : la probabilité passe de 1/3 à 1/2) ; matrice (homothéties : six directions tracées) ; dominos (les vrais coins opposés sont retirés ; quand L + K est impair ils sont de couleurs différentes et la page dit que le plateau se pave ; Gomory énoncé avec son hypothèse) ; polyominos (liste : l'aire n'est plus réduite, le cadre s'agrandit ; forme vide interdite ; « Réussi » exige une forme non vide) ; dérivée (courbe mystère x³/9 − x, dont la dérivée tient dans le cadre) ; dichotomie (bornes arrondies vers l'extérieur).

**Phrases corrigées** : anniversaires (le 29 février abaisse la probabilité) ; rectangles (sinus : rapport 4 ; √x : rapports 2 à gauche et à droite, 2,8 au milieu ; f″ bornée) ; dérivée (« si f est dérivable, sa courbe se confond de près avec une droite non verticale ») ; second degré (valeurs exactes quand les dénominateurs sont petits) ; espace (le vecteur normal donne la direction) ; grenouilles (motif fatal : deux contre deux) ; solitaire (la recherche finit au milieu d'un bord ; elle est limitée à deux secondes) ; compte est bon (les « façons » comptent les solutions plus longues) ; trouver l'erreur (« le plus souvent ») ; implication (extremum intérieur, fonction dérivable) ; coloriage (récurrence des six couleurs par fusion de régions) ; carrés latins (corps à quatre éléments « admis ici »).

**Raisonner.** Blocs au format compact : neuvième argument de `demo`, `'b|cde'` ; `verifier` ignore les étapes sans bloc. Les douze récurrences n'acceptent plus que « initialisation puis hérédité » ou l'inverse. Pièces retouchées : `euclide-algorithme` (11 et 4), `loi-faible-sup` (énoncée à n fixé, univers fini), `bolzano-weierstrass` (choix canoniques), `rang` (un seul ordre), `exp-complexe`, `injectif-surjectif`, `derivee-produit` (continuité admise), `somme-produit-racines`, `racine2` (rangée en Seconde, montrée aussi en Première, renvoi s-01). Renvois : me-05 pour le module, Moivre et l'inégalité triangulaire complexe ; ma-07, ma-12 ; renvoi retiré pour `integre-fini`. `pieceDuJour` tire aussi les pièces montrées « aussi » sous un niveau (les pièces du jour de Seconde, Première et Maths expertes ont donc changé le 29 nov.).

**Dix calculs.** « Limites de fonctions » ne contient plus de limite de suite (quatorze limites de référence, quotients en +∞ et −∞) ; « Racines carrées » : dix-neuf radicandes reconnaissables de tête, de 8 à 300, et quinze produits ; cubes : réponses fausses de même chiffre des unités ; variance binomiale sans p = 0,25 ; somme des 1/2ᵏ jamais écrite en entier ; mots TERRE, RIRE, COLLE ; renvois de cours complétés (s-03, p-05, p-07, t-03, t-08, me-03, sept chapitres de Maths Sup).

**Réponses justes et fausses de Raisonner (demandes de l'auteur, 29 nov.).** `cssRaison` : le message d'une réponse juste porte une pastille verte pleine « ✓ Juste » sur un bandeau teinté ; celui d'une réponse fausse, une pastille rouge « ✗ Faux » (classe `faux`). RÈGLE : le vert et le rouge jugent la réponse du joueur. Dans « Trouver l'erreur », la ligne fautive une fois trouvée est donc marquée en ambre (c'est elle qui est fausse) avec une pastille verte « ✓ l'erreur, trouvée » (le joueur a raison), et une ligne correcte désignée à tort reste grise, le rouge étant dans le message.

**Contrastes.** Chiffres et lettres posés sur les teintes fixes (`ENCRES_TEINTES` de `jeux.js` : blanc sur le bleu et le violet, encre sombre sur les autres) ; numéros des disques de Hanoï dans une pastille claire ; « But du jeu » des polyominos en encre.

**Relectures indépendantes (règle permanente), deux agents en lecture seule**, avant publication. Les corrections qui ont suivi leurs rapports n'ont pas été relues une seconde fois.
- *Raisonner et Dix calculs* (30 000 tirages par thème modifié, toutes les permutations des 168 pièces) : aucune erreur mathématique. Corrigé d'après le rapport : réponse fausse d'`equadiffT` jamais affichée (liste non mélangée) ; « √25 » proposé comme réponse fausse ; « dépasse le programme » trop fort pour le théorème d'Euler (« ne figure pas parmi les contenus du programme ») ; définition auto-référente de φ(k + 1) dans Bolzano-Weierstrass ; « ne dépend que de n » ; lien de cause trop fort pour le logarithme continu ; mention ℤ/nℤ déplacée de l'énoncé vers l'explication ; corrigé de x eˣ en −∞ ramené aux croissances comparées en +∞.
- *Explorations et jeux* (970 millions de réglages pour les suites, 50 536 pour les accroissements finis, 32 000 générations de polyominos) : une erreur dans ma correction des suites, le rang étant faux quand vₖ = uₖ exactement (10 035 réglages ; ajout d'une remontée par comparaison exacte), et quatorze points : verdict « c est le milieu » toujours faux hors du trinôme ; forme vide encore possible pour un pentomino dans un cadre 2 × 2 ; message du solitaire resté à « 400 000 positions » ; messages du parcours faux quand la classe ou le thème ont été changés ; phrase sur « dérivable » dont l'exemple ne réfutait pas ce qu'elle annonçait ; continuité oubliée dans le renvoi de la toile d'araignée ; précisions sur la série alternée ; matrice nulle ; l'outil de contrôle de l'atelier ne s'exécutait pas (commentaire `//` en milieu de ligne, encore). Atelier : aucune figure fausse acceptée à cause de l'agrandissement (vingt familles de figures presque justes).

**Laissé, et pourquoi.**
- Demandent une réécriture de pièces, à faire avec une relecture dédiée : dépendances artificielles dont le message est faux (`sec-colinearite`, `sec-tiers`, `lagrange`, `projecteur`, `bijective-reciproque`…), doublons entre niveaux (`sec-carre-plus-grand` et `carre-plus-grand`, `sec-proba-somme` et `union-additive`), intrus vrais dans un cas dégénéré, thèmes de Dix calculs encore courts, corrigés de Terminale arrêtés à la règle.
- Choix de l'auteur : l'intitulé « type TFJM² de Marie ».
- Sans conséquence mathématique : ordre des pièces du jour (même chapitre plusieurs jours de suite), passage de minuit page ouverte, intervalles au point-virgule ou à la virgule selon le niveau, « ≈ » devant quelques valeurs exactes, sudoku 4 × 4 (niveaux 2 à 5 inexistants), « Remplir une case » à partir d'un chiffre faux de l'élève, taquin (« au moins 2 coups » à côté de « ne peut pas être rangée »), gel de la page pendant le calcul du minimum des polyominos, renvois « faibles » vers t-07, références à compléter (Schwenk, *Math. Mag.* 64, 1991 ; Appel, Haken et Koch) faute de vérification par recherche web.
- Banque du « Compte est bon » : les tirages repassent à partir de février 2027 ; à allonger avant.
- Hors domaine, transmis par l'audit : chapitres de cours où manquent des résultats cités, bouton « Exécuter » de l'atelier Python, olive de la barre.

**Leçon de méthode.** Dans un remplacement fait par script, ne jamais ajouter un commentaire `//` au milieu d'une ligne qui porte plusieurs instructions : il avale la suite (arrivé dans `jour.js`, vu par `node --check`). Employer `/* … */`.

**Retouche du même jour (demande de l'auteur).** L'encadré « À retenir » (et le détail des deux sens dans « Nécessaire ou suffisant ? ») n'a plus de marge blanche ni de filet à gauche : il occupe toute la largeur du cadre, sous le bandeau du message, séparé de lui par un filet fin (`cssRaison`).

**Parcours du jour, étape faite (demande de l'auteur, 30 nov. 2026).** La carte d'une étape faite est entièrement teintée de vert (17 % de `--tan` sur la surface), bordée de vert, avec une pastille verte pleine « ✓ fait » et un numéro vert ; le liseré de gauche garde la couleur de l'activité (indigo du calcul, or de Raisonner). Styles dans `parcours.js`.

### 171. Parcours du jour : les étapes faites sont propres à chaque classe (1er déc. 2026)

Demande de l'auteur. Jusque-là, changer de classe effaçait les étapes faites, et « Le compte est bon » restait marqué « fait » d'une classe à l'autre quand le niveau du compte était le même (Terminale, Terminale + Maths expertes et Maths Sup ont le même nombre du jour, au niveau 2). Désormais chaque classe a ses marques, gardées pour la journée : en quittant une classe on les range, en y revenant on les retrouve.

**Mémoire `atlas-parcours`** : `{ niveau, jour, faits, parNiveau }`. `faits` reste l'état de la classe choisie (c'est ce champ que relit la pastille de la barre du haut) ; `parNiveau` (`{ classe: faits }`) garde celui des autres classes ; tout repart de zéro le lendemain. `changerNiveau(n)` de `jour.js` fait l'échange ; `parcours.js` l'appelle.

**« Le compte est bon »** est maintenant noté dans `faits['compte-est-bon']`, comme les autres étapes : `validerCompte(niv)`, appelée par l'activité quand le nombre du jour est trouvé sans avoir affiché la solution, marque l'étape si `niv` est le niveau du compte de la classe choisie (que l'activité ait été ouverte depuis le parcours ou non, comme avant). La mémoire propre du compte (`atlas-compte-est-bon`) ne sert plus au parcours, sauf une fois : une mémoire d'avant ce changement (sans `parNiveau`) reprend le compte du jour pour la classe choisie. Conséquence assumée : un élève qui passe de Maths Sup à Terminale doit refaire le même nombre pour le marquer en Terminale ; l'activité lui dit qu'il a déjà été trouvé et le laisse le refaire.

**Gabarit, domaine À propos** : dans `majParcours` (pastille de la barre du haut), une modification locale d'une ligne, à signaler à ce domaine : le compte se lit dans `m.faits` comme les cinq autres étapes, et non plus dans `atlas-compte-est-bon`. Les variables `cb` et `NIV_COMPTE` y restent déclarées.

Contrôle : `outils/activites_controles/parcours_classes.js` (mémoire ancienne reprise, changement de classe aller et retour, rechargement, lendemain, mémoire abîmée ; la pastille suit) ; `parcours_regles.js` repassé.

### 172. Bac à sable Python : le code remplit son cadre (2 déc. 2026)

Signalé par l'auteur : dans le bac à sable, le code s'arrêtait au milieu du cadre de l'éditeur, avec un vide en dessous. Cause : la conversation Cours a rendu réglable à la souris la hauteur de l'éditeur et de la console (poignée au bas du cadre), et cette hauteur, gardée dans le navigateur (`atlas-atelier-hauteurs`), vaut pour tous les ateliers. Dans la disposition « cote », le cadre de l'éditeur a la hauteur de la colonne de droite : une hauteur fixée ailleurs y laissait donc un vide, et tirer la poignée vers le haut n'y changeait rien. Correction, dans le bloc « cote » de `python/atelier.js` (le seul de ce fichier qui relève des Activités) : `.atelier.cote .at-zone, .atelier.cote .at-sortie { flex: 1 1 auto !important; }`. La hauteur fixée devient une hauteur de départ ; le code et l'affichage de la console s'étirent jusqu'au bas de leur cadre. Tirer la poignée vers le bas agrandit toujours le cadre ; un code plus long que le cadre y défile. Rien ne change hors de la disposition « cote » ni sous 721 px. Vérifié à 1900 px (hauteur fixée petite, grande, absente ; poignée tirée) et à 390 px.

**Trouver l'erreur, pièce `non-nulle-inversible` (signalé par l'auteur, 5 déc. 2026).** La colonne du produit, écrite (1 − 1 ; 1 − 1), se lisait comme une matrice carrée de lignes (1, −1) : elle est écrite (1 × 1 + 1 × (−1) ; 1 × 1 + 1 × (−1)), et la justification dit que AX est une colonne. RÈGLE : dans une colonne ou une matrice, pas de coefficient de la forme « a − b » sans signe × ni parenthèses, qui se confond avec deux coefficients. Recherche faite dans toutes les pièces : c'était la seule colonne dans ce cas. Relecture indépendante (règle permanente) : rien de faux ; corrigé d'après le rapport : l'explication, le « à retenir » et l'indice s'appuyaient sur le déterminant, qui vient au chapitre suivant (ma-17) alors que la pièce renvoie à ma-16 ; ils reposent maintenant sur AX = 0 avec X non nulle, le déterminant n'étant plus qu'annoncé ; « parmi les nombres réels ou complexes » ; colonne nulle nommée dans la justification de la ligne 3. Ces corrections n'ont pas été relues une seconde fois.

### 173. Bac à sable Sage : idée étudiée puis abandonnée par l'auteur (13 déc. 2026)

L'auteur a demandé un bac à sable Sage, sur le modèle du bac à sable Python. Rien n'a été construit ni publié. Ce qui a été établi, pour ne pas refaire le chemin :
- *Sage dans le navigateur* : pas mûr. Le seul portage complet passe par un émulateur x86 (v86), environ cent fois plus lent que Sage natif (annonce sur sage-devel, février 2026). Le fork modulaire passagemath porte Sage vers WebAssembly par morceaux, mais aucun fichier pour navigateur n'est sur PyPI (vérifié pour vingt-cinq paquets, version 10.8.16) et, d'après sa liste de suivi (copie du 27 sept. 2026), PARI, GAP, Singular et ECL/Maxima ne sont pas portés, FLINT est « en cours ». L'essai réel n'a pas pu être fait : le dépôt emscripten-forge n'est pas joignable depuis l'environnement de travail, et aucun navigateur n'était relié à la session.
- *Imiter Sage au-dessus de SymPy* : la syntaxe se traduit, pas le comportement (anneaux, parents, conversions) ; écarté comme trompeur pour un public de Master.
- *SageMathCell* (serveur public de SageMath, ou le même logiciel sur un serveur à soi) : seul moyen d'exécuter du vrai Sage ; le programme quitte le navigateur. Le faire tourner sur le VPS de l'Atelier a été déconseillé (données d'élèves sur la même machine, 4 Go de mémoire) ; un second VPS dédié a été proposé.
- *Giac/Xcas* : alternative sérieuse qui tourne dans le navigateur (moteur d'environ 12 Mo, licence GPL3, archive `giacjs.tar.gz` installable par npm). Un « bac à sable de calcul formel » fondé sur Giac a été proposé ; essai de faisabilité non fait, licence du site non vérifiée.
Décision de l'auteur : abandon. Ne pas reproposer sans élément nouveau (portage de PARI et FLINT dans passagemath, par exemple).
