# Tome 3 — Images : prompts, identifiants, état

*Douze images générées avec Magnific le 3 décembre 2026 (mode auto, 2 k, 135 crédits l'image, 1 620 crédits), d'après les seules légendes du texte, avec les blocs de style « Gravure » et « Scène » du tome 1. **Aucune photographie n'a été donnée au générateur** (décision de l'auteur du 3 décembre) : les photos de référence reçues ce jour-là et la* Flore forestière *n'ont servi qu'au contrôle. Le Jacques a pour seule référence sa planche modèle v0 (`JNhfAn4Oq4`). Les originaux 2 k sont dans le projet personnel Magnific de l'auteur ; les copies du dépôt font 1 024 px. Statut : maquette d'étude.*

| Page | Identifiant | Format | Sujet | Contrôle et réserves |
|---|---|---|---|---|
| 1 | `yibRRRHPW9` | 3:4, gravure | Une graine d'épicéa et son aile. | Conforme aux photos de graines et à la planche de Thomé : graine pointue au bas de l'aile, aile trois à quatre fois plus longue. |
| 3 | `BhZaaEDoQR` | 3:4, scène | Le Jacques sur la neige, un cône en travers du bec, devant un tronc écorcé et gravé. | Jacques conforme à sa planche. Cônes pendants, longs : bien. Le cône tenu est un peu court (10 à 16 cm pour un oiseau de 34 cm : il devrait faire presque la moitié du geai). Les galeries du tronc sont de simples traits verticaux à barbes : acceptable de loin. |
| 4-5 | `IfGEEbjtvE` | 3:4, gravure | Rameau, coussinets, bourgeon, cône pendant. | Conforme à la Flore : aiguilles tout autour, rabattues vers l'avant, rameau dénudé râpeux, bourgeon ovoïde, cône allongé pendant. Ce n'est qu'un élément de la planche : manquent la coupe de l'aiguille, les écorces, la silhouette, l'encart du sapin. |
| 10 | `tCzuukDmZJ` | 3:4, scène | Cône femelle dressé rouge violacé, chatons mâles rouges puis jaunes, pollen. | Conforme aux photos de référence. Le cône femelle est un peu gros par rapport aux chatons ; les deux pousses vert clair à sa base sont justes pour la saison. |
| 11 | `nVwDDh8YQD` | 4:3, gravure | Le typographe de profil, goutte de résine. | **À reprendre.** La troncature creusée de l'arrière est bien là, mais elle porte six ou sept dents de chaque côté : le typographe en a quatre. L'antenne est trop longue et annelée. |
| 15 | `CqT55wXEEy` | 3:4, gravure | Système de galeries : chambre, deux galeries maternelles, galeries larvaires, loges. | Conforme à la description de l'article [24] et à la photo de référence : galeries maternelles droites, larvaires à angle droit, élargies, loges au bout. Trop régulier pour être naturel : acceptable pour un schéma. |
| 16 | `huYFFygvqL` | 1:1, scène | Galle en ananas du chermès. | Conforme aux deux photos de l'auteur : à la base de la pousse, loges bordées de rouge, pointes d'aiguilles, la pousse continue. |
| 19 | `gOCPPWgSXO` | 3:2, gravure | Quatre cônes mangés. | Écureuil (trognon filandreux, toupet à la pointe) et mulot (trognon net, effilé) : conformes aux photos et aux sources. Pic : plausible. **Bec-croisé à reprendre** : cône trop court et trop large, écailles épaisses comme celles d'un pin. |
| 26 | `ks8ggAV16B` | 3:2, gravure | Cône sec ouvert, cône mouillé fermé, trois graines. | Le principe est juste. Les écailles du cône ouvert sont trop ondulées et retroussées. |
| 37 | `rgtUUDIxtc` | 3:2, scène | Vieil épicéa de pré-bois, vaches à l'ombre, muret. | Conforme à la légende ; vaches de type montbéliard. À confronter à un vrai épicéa de pré-bois du Haut-Jura (rien vu sur place). |
| 40-41 | `O6q33I8ynm` | 3:4, scène | L'immeuble. | Présents : mulot, dôme de fourmilière, lynx, pic noir, pic épeiche, chevêchette dans sa loge, écureuil, bec-croisé, deux mésanges. Manquent : typographe, clairon, chalcographe, galle, campagnol, le Jacques (à ajouter à la mise en page, avec les numéros). Des champignons en console ont été ajoutés sur le tronc sans avoir été demandés. Le bec-croisé n'est pas pendu la tête en bas. |
| 49 | `ks8gg0V16B` | 3:2, scène | Le sanglier lève une sangle ; le fromage sanglé. | **À reprendre.** Le geste et l'outil sont bons, le visage n'est pas visible. Mais la sangle du fromage a reçu une boucle de ceinture, et le costume est d'autrefois alors que le métier est décrit au présent. Décor de haute montagne, trop alpin pour le Jura. |

Figure dessinée en vectoriel (non générée) : page 58, `p58-carte-arbres-de-levier.png`, par `outils/carte_levier_tome3.py`.

Restent à produire : quarante et un cadres (pages 2, 6-7, 8, 9, 12, 13, 14, 17, 18, 20 à 25, 27 à 36, 38, 39, 42 à 48, 50 à 57, 59, 62 à 64, dont plusieurs figures vectorielles de gabarit).

## Échelles et légendes (3 décembre 2026, sur remarque de l'auteur)

- **Règle et pièce de 1 €** posées sous cinq dessins par `outils/echelle_images_tome3.py` (fichiers `-echelle.jpg`), dessinées et non générées : pages 4-5 (calée sur un cône de 16 cm), 15 (galerie maternelle de 10 cm), 19 (trognon de 13 cm), 26 (cône de 13 cm) ; page 11, une barre d'un millimètre (insecte de 5 mm). Les dimensions de calage sont prises dans les fourchettes sourcées (cône de 10 à 16 cm ; galerie de 8 à 15 cm ; typographe de 4,5 à 6 mm).
- **Sans échelle, faute de dimension sourcée** : la graine (page 1), les fleurs (page 10), la galle (page 16).
- **Légendes récrites** pour dire exactement ce que montre chaque dessin (pages 1, 3, 4-5, 10, 11, 15, 16, 19, 26, 37, 40-41, 49, 58) ; ce qui reste à dessiner est entre crochets à la suite.
- Page 58 : la carte sur fond de Cassini fournie par l'auteur est placée sous la carte des positions.

## Deuxième série — 3 décembre 2026 (38 images, Magnific, mode auto, 2 k)

Même règle que la première série : générées d'après les légendes, blocs de style « Scène » et « Gravure » du tome 1, référence `JNhfAn4Oq4` pour le Jacques ; aucune photo envoyée n'est donnée au générateur, elles servent au contrôle. Copies 1 024 px dans ce dossier ; l'identifiant Magnific est dans le nom du fichier.

| Page | Fichier | Contrôle et réserves |
|---|---|---|
| 2 | p02-jacques-loupe_ov2fAMO829 | 2e essai (le 1er, `lJfym1Agv9`, portait cape, casquette et main humaine : écarté). Le Jacques tient la loupe d'une patte dessinée comme un bras : à reprendre. |
| 8, 13, 18, 23, 34 | arbres des quatre saisons et adulte | Dessins d'après description, pas l'arbre suivi : à remplacer par les photographies de l'auteur. |
| 9 | p09-debourrement | Bourgeon trop gros par rapport au rameau. |
| 11 | essai `fH0b0P2CDY` non retenu | Sept dents au lieu de quatre, comme le premier : planche à dessiner à la main. |
| 12, 20, 62 | le Jacques | Conforme à la référence. P. 20 : bec du bec-croisé non croisé à cette taille. |
| 14 | racines ; entrée de galerie | Trou d'entrée et insectes trop gros. |
| 16 | p16-tronc-attaque-signes | Quatre des six signes ; pas les morsures résinées. |
| 17, 22, 27, 45 | scènes | Rien à signaler. |
| 19 | p19-cone-bec-croise_P35Z5fG42C | Écailles fendues et écartées : forme à contrôler sur un cône ramassé. |
| 21 | litière et cône coupé | Typographes trop gros ; coupe du cône schématique. |
| 24 | épicéa de Noël ; parcelle | Rien à signaler. |
| 25 | rondelles et table de violon | Schéma ; nombre de cernes sans valeur. |
| 28 | écaille, graine, cône coupé | Deux graines par écaille : conforme. Sans échelle. |
| 29 | branche deux années | Rien à signaler. |
| 31, 32, 33, 35, 39, 44 | vie de l'arbre | P. 31 : pas à la même échelle. P. 32 : insectes non contrôlés à l'espèce. |
| 38 | pic tridactyle et chevêchette | Calotte jaune, pas de rouge : conforme aux photos de contrôle. |
| 42-43 | cinq à connaître | Clairon rouge, noir et blanc : conforme à la photo de contrôle. Pas à la même échelle. |
| 48 | boisselier, ferme, boîte | Costume et geste d'après description : à doubler d'un document ancien. |
| 49 | p49-sanglier-sangle_nVwD7cEYQD | Remplace `ks8gg0V16B` : vêtements actuels, plus de boucle. Outil à contrôler. |
| 55 | cône dans l'eau (recadré) ; écorce en main | Le cône sec de gauche était un cône de pin : coupé au recadrage. |
| 63 | rameau et cône de douglas | Bractées à trois pointes peu lisibles. |

Crédits : 39 générations à 135 = 5 265 crédits.

## Figures vectorielles — `outils/figures_tome3.py`

p06-07 carte en trois teintes (schéma par départements) ; p30 quatre cercles ; p36 échelle des vies ; p46 Europe, refuges et routes ; p51 cinq blocs ; p52 graphiques ; p54 fiche « Mon épicéa » ; p57 grille des douze glands ; p64 les vingt-cinq dos. Chaque figure ne porte que des chiffres déjà sourcés dans le texte.

## Restent à produire

Rameaux des cousins (p. 6-7) : exactitude botanique hors de portée du générateur. Deux cartes de France de la mortalité (p. 47) et carte des pessières (p. 53) : données de l'inventaire à obtenir. Carte Cassini du Haut-Jura (p. 50) : export QGIS de l'auteur. Bandeau « en poche » (p. 56) : à monter à partir des planches des p. 4-5 et 19.

## Reprise du 3 décembre 2026, après-midi — galeries (page 15)

`p15-galeries_WDJoSURcXe` remplace `CqT55wXEEy`, à la demande de l'auteur : les couloirs des larves étaient de largeur constante ; ils partent maintenant fins de la galerie de la mère et s'élargissent jusqu'à la loge. Trois essais (`u5Mjc0KQLD`, `WDJoSURcXe`, `dt3C965XSL`), le deuxième retenu. Réserves : une vingtaine de couloirs par galerie, écartés, là où une vraie écorce en porte davantage et plus serrés ; règle calée pour une galerie maternelle d'environ 9 cm (fourchette sourcée : 8 à 15 cm).

## Reprises du 3 décembre 2026, fin d'après-midi (demandes de l'auteur)

| Page | Fichier | Ce qui change, contrôle et réserves |
|---|---|---|
| 6-7 | p06-07-rameaux-des-cousins_YM7tzEKWeC | Nouveau : quatre rameaux (commun, Sitka, bleu, Serbie). D'après description, non contrôlé espèce par espèce. |
| 16 | p16-tronc-attaque-signes_vQWxmJHa47 | Remplace `xSmwmVVjfW` (tronc trop épais) : arbre élancé, sciure au pied, trous, écorce tombée, cime rousse. Deux essais, le second retenu. |
| 19 | p19-trois-cones-manges_WDJmnbFcXe | Remplace `gOCPPWgSXO` (trognon du mulot trop épais, quatrième cône raté) : trois cônes, le trognon du mulot mince comme un crayon. Deux essais. Règle : 48 px/cm, soit un cône de près de 14 cm. |
| 21 | p21-cone-coupe_SyE2lehUb8, monté avec la litière de `lJfyhADgv9` | Nouveau cône coupé : pointe, pédoncule, graines sous les écailles. Deux essais. |
| 30 | p30-fond-pessiere-vue-du-ciel_p86uMSuehw | Fond de la figure des quatre cercles, tracés par-dessus en vectoriel. |
| 53 | p53-coupe-qui-repousse_jUh6re4LD0 | Nouveau : une coupe qui repousse en mélange. Remplace la carte des pessières, faute de données. |
| 56 | p56-trois-gestes_ov2bX9f829 | Nouveau : les trois gestes ; monté au-dessus des trois cônes de la page 19. |

Figures et cartes : `p47-carte-crise-scolytes` (schéma par régions, chiffres de la page 47) ; `p50-carte-cassini-haut-jura` (positions du géocodeur de l'IGN, `donnees/ign-geocodage-haut-jura.json`, script `outils/carte_haut_jura_tome3.py`). Page 58 : la carte vectorielle de Levier est retirée, reste le fond Cassini de l'auteur. Crédits : 12 générations, 1 620 crédits.

## Reprise du 3 décembre 2026, soir — ouverture (page 3)

`p03-jacques-cone-tronc-grave_KLo4gGEkqp` remplace `BhZaaEDoQR`, à la demande de l'auteur : sur le tronc écorcé, les galeries des larves partent fines de la galerie centrale et s'élargissent en s'en écartant, jusqu'à une loge. Trois essais (`KLo4gGEkqp`, `fH0l59UCDY`, `LwvROTtswO`), le premier retenu. Le Jacques est conforme à sa planche ; le cône tenu fait à peu près la moitié de l'oiseau. Réserve : les systèmes de galeries sont dessinés très gros par rapport au tronc. 405 crédits.

## Reprise du 3 décembre 2026, soir — le typographe (page 11)

`p11-typographe-d-apres-photo` remplace `nVwDDh8YQD` (dents en trop). Ce n'est pas une image générée : c'est un dessin au trait tiré, par traitement d'image local (`PIL`, trait par « dodge » et hachures), d'une macrophotographie fournie par l'auteur le 3 décembre 2026 ; l'envoi de la photo à Magnific n'a pas été possible depuis la session. La morphologie est donc celle de la photo : dents de la déclivité, pronotum en capuchon, pilosité. Barre : 243 px pour 1 mm, le corps posé à 5 mm (4,5 à 6 mm). **Auteur et droits de la photographie à confirmer : tant que ce n'est pas fait, l'image et le PDF qui la contient ne sont pas déposés sur le dépôt public.**

## Mise en page du 3 décembre 2026, soir

Page 26 : `p26-cone-sec-mouille_ks8ggAV16B-recadre` (les marges latérales coupées) pour que la planche occupe toute la hauteur de la page ; même calage de la règle (37,8 px/cm). Bas de page : 121 bulles du Jacques ajoutées pour combler les pages, sujet par sujet ; chacune reprend un fait déjà écrit et sourcé sur sa page.

## Reprises du 3 décembre 2026, 18 h 30 — pleines pages, sangles, carte

| Page | Fichier | Ce qui change |
|---|---|---|
| 33 | p33-plantation-et-foret-melee_gOCGyE3SXO | Refait en hauteur (plantation en haut, forêt mêlée en bas) pour occuper la page. L'extension automatique de l'ancien dessin (`N21pZl16D9`) donnait trois bandes séparées : écartée. |
| 35 | p35-chablis-galette_s7a2JCkl8e | Refait en hauteur. Extension `XmR5tcmBfo` écartée. |
| 37 | p37-epicea-de-pre-bois_dt3bI0EXSL | Même dessin, étendu en hauteur (ciel, pâture, muret). |
| 39 | p39-mort-debout-vingt-ans_SyE4Ek4Ub8-vertical | Même dessin, les deux arbres remontés l'un au-dessus de l'autre. |
| 42-43 | p42-43-cinq-a-connaitre_mEnjCI3hJQ | Refait en hauteur ; clairon conforme à la description de l'INPN. |
| 45 | p45-sous-les-epiceas_SyEzPHFUb8 | Refait en hauteur, vu par un promeneur adossé à un tronc. Extension `5jB4xQ7Kxe` écartée. |
| 49 | p49-sanglier-sangles_ks8NsWt16B | Refait d'après la description des photographies de sangles reçues (aucune n'a été donnée au générateur : elles viennent de sites) : sangles courtes posées en travers du tronc ; fromages cerclés d'une sangle brun-rouge fermée par une cheville. Deux essais. |
| 50 | p50-carte-cassini-haut-jura | Frontière tracée d'après les limites des communes françaises (france-geojson, IGN Admin Express) ; forêt du Risoux en hachures, emprise approchée (ellipse autour du point de l'IGN). |

Crédits : 4 extensions (520) et 6 générations (810).

Page 16, 3 décembre 2026, 19 h : `p16-epicea-attaque-trois-signes_LwvZdAzswO` remplace `vQWxmJHa47`, trop petit pour être lu : l'arbre entier et trois médaillons (cime rousse, écorce tombée, trous et sciure au pied). Deux essais, 270 crédits ; le premier n'a pas pu être relu (erreur du service). Monté sous la galle, en pleine page.

Page 21, 3 décembre 2026, 19 h : le cône coupé (`SyE2lehUb8`) était dessiné dressé, pédoncule en bas, comme un cône de sapin. Il est retourné : pédoncule en haut, pointe en bas, écailles couchées vers la pointe. Réserves : graines dessinées trop grosses, écailles trop épaisses et trop courbes pour un cône fermé ; c'est un schéma.

Page 11, 3 décembre 2026, 19 h : le dessin au trait tiré de la photo était peu lisible. Remplacé par la photographie elle-même, détourée sur fond blanc, ombres éclaircies, contours renforcés (traitement local, `PIL`). Ce n'est plus un dessin : c'est la photo retouchée. Auteur et droits toujours à confirmer ; toujours hors du dépôt public.

## Page 11, 3 décembre 2026, 19 h — le typographe, planche d'entomologiste

`p11-typographe-planche_4RKMqV89Aa` remplace toutes les versions précédentes, dont celles tirées de la photographie (retirées, jamais déposées). Dessin généré d'après une description écrite de l'insecte, dans le style d'une planche d'entomologiste ; la photographie reçue n'a pas été donnée au générateur, elle a servi au contrôle. Quatre essais (`5jB4ey5Kxe`, `4RKMqV89Aa`, `huYLGjDvqL`, `eIiq9HedqL`), le deuxième retenu : quatre dents au bord de la déclivité, la troisième la plus grosse, conforme à la fiche du DSF. Réserves : élytres un peu plus longs que sur la photo, massue de l'antenne portée trop loin de la tête. Barre : 187 px pour 1 mm, corps posé à 5 mm. 540 crédits.

Page 21, 3 décembre 2026, 19 h 15 : à la demande de l'auteur, les deux bouts du cône coupé sont échangés sans toucher aux écailles (`outils/cone_coupe_p21_tome3.py`, déformation ligne par ligne autour de l'axe, pas de nouvelle génération). Fichier `p21-cone-coupe_SyE2lehUb8-pedoncule-en-bas.jpg` : pédoncule en bas, pointe en haut, écailles couchées vers la pointe. Le cône est donc montré posé debout, et non pendant. Réserves inchangées (graines trop grosses) ; les petites pointes du bord extérieur regardent encore vers le pédoncule.

Page 21, 3 décembre 2026, 19 h 20 : à la demande de l'auteur, le cône coupé est retiré de la page. Il ne reste que la litière sous la neige (`lJfyhADgv9`, recadrée : `p21-litiere-sous-la-neige_lJfyhADgv9-recadre.jpg`), sur toute la largeur de la page. Le montage, le cône `SyE2lehUb8` et `outils/cone_coupe_p21_tome3.py` sont supprimés. Le cône coupé en long reste montré page 28.

Page 28, 3 décembre 2026, 19 h 25 : l'auteur signale que, dans le cône coupé en long de `0eyX7LNTfW`, les graines étaient dessinées vers l'extérieur. Cône seul régénéré d'après description (gravure au trait, cône pendant, pédoncule en haut, écailles couchées vers la pointe, une graine au pied de chaque écaille, contre l'axe), trois essais : `BhZKM8EoQR` (retenu), `dt3bTBwXSL`, `p86HcdYehw`. Fichier `p28-cone-coupe-graines-contre-l-axe_BhZKM8EoQR.jpg`, monté à la place de l'ancien cône dans `p28-ecaille-graine-cone-coupe_montage.jpg` (resserré à 85 % en largeur : le dessin était trop trapu). Réserves : graines encore un peu grosses, cône plus court que nature.

Page 37, 3 décembre 2026, 19 h 30 : l'auteur signale un vide de branches au milieu du tronc de l'épicéa de pré-bois (`dt3bI0EXSL`). Image reprise avec elle-même pour référence, consigne : combler le vide par des branches retombantes, ne rien changer d'autre. Deux essais : `1lI6ktBr4r` (retenu), `5jB4b8lKxe`. Houppier continu de la cime aux branches basses ; vaches, muret et lisière conservés.

Page 49, 3 décembre 2026, 19 h 35 : l'auteur envoie une photographie (un tronc écorcé, le liber découpé en longues lanières dans le sens du tronc, une personne en polaire orange qui en tient une poignée) et demande de refaire le sanglier d'après elle, en gardant les fromages. La photographie n'a pas été donnée au générateur : scène décrite par écrit, deux essais, `UPuY2nlwny` (retenu) et `IfGx5rOtvE`. Fichier `p49-sanglier-leve-les-sangles_UPuY2nlwny.jpg`, monté au-dessus des fromages de `ks8NsWt16B` (`p49-fromages-sangles_ks8NsWt16B-recadre.jpg`) dans `p49-sanglier-et-fromages_montage.jpg`. Visage hors cadre. Réserve : aucun outil visible (plumette, cuillère), alors que le texte les nomme.

Page 49, 3 décembre 2026, 19 h 40 : l'auteur demande des sangles moins longues, à la mesure du tour d'un mont-d'or (42 ou 50 cm selon le texte, source [65]). Scène reprise avec `UPuY2nlwny` pour référence, consigne : lanières d'environ 45 cm, de la longueur d'un avant-bras, coupes en travers du tronc. Deux essais : `UPuYz3bwny` (retenu), `huYsjKFvqL`. Fichier `p49-sanglier-sangles-courtes_UPuYz3bwny.jpg`, monté au-dessus des fromages. Réserves : les sangles paraissent épaisses et raides, comme de petites planches, alors que le liber est mince et souple ; aucun outil visible.

Page 49, 3 décembre 2026, 19 h 45 : l'auteur trouve le tronc trop long (il semblait continuer au fond) et les sangles trop courtes. Scène reprise avec `UPuYz3bwny` pour référence : bille courte dont on voit le bout scié, sangles d'environ 50 cm, souples. Deux essais : `vQWllGEa47` (retenu), `cpOCCUK0eP`. Fichier `p49-sanglier-bille-et-sangles_vQWllGEa47.jpg`. Réserves : la bille est très courte (deux mètres environ) ; les sangles à terre paraissent plus longues que celles tenues en main ; aucun outil visible.

Page 49, 3 décembre 2026, 19 h 50 : l'auteur envoie une seconde photographie (un tronc écorcé en diagonale, des paquets de sangles posés à cheval en travers, lumière rasante ; capture d'une recherche d'images, auteur non connu) et demande d'en faire une illustration exacte en partant de l'image. La photographie n'a pas été donnée au générateur (envoi impossible, et règle « contrôle seulement » pour les photos d'autrui) : scène décrite par écrit, deux essais, `gOCzYx6SXO` (retenu) et `SyEnWxuUb8`. Fichier `p49-sangles-en-paquets-sur-le-tronc_gOCzYx6SXO.jpg`, monté au-dessus des fromages. Ce n'est donc pas un décalque : même sujet, même cadrage, détails différents. Il n'y a plus de personnage.

Page 51, 3 décembre 2026, 19 h 55 : à la demande de l'auteur, la page de droite (figure des cinq blocs, sa légende et trois bulles) est supprimée. `p51-cinq-blocs.png` reste dans le dossier, sans emploi. Le livre passe à 139 pages.

## Pleine définition, 3 décembre 2026, 20 h 15

Les 53 originaux (1 536 × 2 048, 2 048 × 2 048, 3 072 × 2 048, 2 048 × 1 536, 1 440 × 2 560 px) ont été fournis par l'auteur en une archive, le serveur d'images n'étant pas joignable d'ici. Tous les aperçus (600 × 800 ou 1 024 × 683 px) sont remplacés :
- fichiers simples : l'original, ramené à 1 800 px de large au plus, après contrôle qu'il correspond bien à l'aperçu (`outils/images_pleine_definition_tome3.py`) ;
- recadrages et montages (pages 16, 21, 26, 28, 39, 49, 55) : remontés à partir des originaux, à la même place et à la même échelle que dans l'aperçu (`outils/images_pleine_definition_tome3_montages.py`) ;
- règles et pièces de 1 € : redessinées par `outils/echelle_images_tome3.py`, dont les cotes suivent maintenant la largeur de l'image.
Résultat dans le PDF : toutes les grandes images sont à 268 points par pouce ou plus (elles étaient entre 105 et 195). Les originaux eux-mêmes ne sont pas dans le dépôt : ils restent chez Magnific, sous les identifiants de ce journal.
