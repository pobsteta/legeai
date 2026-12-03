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
