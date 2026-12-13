# Bitcoin et les ordinateurs quantiques : guide en langage simple

13 décembre 2026 · ElChefZ

*Ce guide explique, sans connaissances techniques préalables, de quoi traite l'étude « Toward a Quantum-Resistant Bitcoin Architecture » (version 2.8). C'est un point de départ, qui ne remplace pas le texte complet, rédigé en anglais.*

## L'essentiel

- **La menace est réelle, mais elle n'est pas encore là.** Un ordinateur quantique suffisamment grand pourrait falsifier les signatures numériques qui protègent le bitcoin. Aucune machine actuelle n'en approche, et l'étude ne s'avance sur aucune date.
- **Une seconde menace, non confirmée, est apparue en décembre 2026.** Des rapports ont décrit une attaque contre le même type de cryptographie, qui n'aurait besoin d'aucun ordinateur quantique. Aucun article n'a été publié et aucune attaque contre la courbe de Bitcoin n'a été démontrée, mais les entreprises qui font tourner le système de certificats du web ont commencé à remplacer leurs clés en quelques jours.
- **Le minage n'est pas le point faible.** Le minage et les fonctions de hachage de Bitcoin tiendraient ; ce sont les signatures, qui prouvent qui possède les pièces, qui céderaient.
- **Toutes les pièces ne sont pas exposées de la même façon.** Une pièce devient plus facile à attaquer dès que la clé publique de son propriétaire est apparue sur la blockchain. Selon les estimations, environ 30 % de tous les bitcoins sont dans ce cas aujourd'hui, en grande partie à cause de la réutilisation d'adresses.
- **Une voie existe, et elle coûte de l'espace dans les blocs.** L'étude propose de masquer les clés, d'ajouter des signatures que les ordinateurs quantiques ne peuvent pas casser et de planifier une migration. Les nouvelles signatures sont plus volumineuses, donc chaque bloc contiendrait moins de transactions.
- **La raison d'agir maintenant, c'est le temps, pas la panique.** Les précédentes mises à jour de Bitcoin ont demandé des années de conception et d'activation, et une migration de cette ampleur prendrait probablement plus longtemps.

## Quel est le problème

Chaque portefeuille bitcoin possède deux nombres liés. La **clé privée** est secrète et fonctionne comme l'unique clé d'un cadenas. La **clé publique** en est dérivée et fonctionne comme le cadenas lui-même : tout le monde peut la voir et vérifier qu'une transaction a bien été « ouverte » par son propriétaire. Cette vérification, c'est la **signature numérique**.

Avec des ordinateurs ordinaires, remonter du cadenas à la clé est pratiquement impossible : cela prendrait bien plus de temps que l'âge de l'univers. Un **ordinateur quantique** suffisamment puissant, utilisant une méthode appelée algorithme de Shor, y parviendrait. Quiconque retrouve une clé privée peut déplacer les pièces qu'elle protège.

Les autres éléments de Bitcoin sont bien moins touchés. Le minage et les fonctions de hachage qui relient les blocs ne sont que modérément affaiblis par les ordinateurs quantiques, et l'étude ne les considère pas comme le problème urgent. Le point faible, ce sont les signatures.

## À quel point les ordinateurs quantiques sont-ils proches

Les ordinateurs quantiques se mesurent en **qubits**. Les qubits actuels font souvent des erreurs, si bien que l'on regroupe de nombreux qubits physiques pour former un **qubit logique** fiable.

| | Ce qu'il faut | Où l'on en était en 2026 |
| --- | --- | --- |
| Qubits logiques | Moins de 1 450 pour casser une clé Bitcoin | Environ 70 dans les plus grandes démonstrations publiques |
| Qubits physiques | Moins de 500 000 | Aucune machine à cette échelle avec le taux d'erreur requis |
| Temps pour casser une clé | Quelques minutes, une fois une telle machine construite | Impossible aujourd'hui |

Ce besoin provient d'une estimation de 2026 réalisée par des chercheurs de Google et leurs coauteurs. Le circuit exact n'a pas été publié ; les auteurs l'ont étayé par une preuve cryptographique. Les besoins ont fortement baissé au cours de la dernière décennie grâce à de meilleures méthodes, et le matériel continue de progresser, mais l'écart reste important. L'étude se garde volontairement de deviner quand il sera comblé.

## Un second type de menace

Début décembre 2026, plusieurs rapports ont décrit une faiblesse dans la cryptographie sur courbes elliptiques, les mathématiques sur lesquelles reposent les signatures de Bitcoin, qui n'aurait besoin d'aucun ordinateur quantique. Le coût rapporté allait de centaines de millions à des milliards de dollars, ce qui le mettrait à la portée d'un État et hors de portée des attaquants ordinaires. Aucun article n'a été publié, aucune courbe n'a été nommée et aucune attaque contre la courbe de Bitcoin n'a été montrée. L'étude l'enregistre comme rapporté, non comme établi.

Ce qui a suivi est instructif en soi. Les entreprises derrière le système de certificats du web n'ont pas attendu. Cloudflare a commencé à remplacer les clés de plus de cent millions de certificats, et les navigateurs et Windows ont fixé des dates début 2027 pour cesser de faire confiance aux anciennes. Le remplacement est une courbe ordinaire plus grande, et non une courbe résistante au quantique, car les signatures résistantes ne peuvent pas encore être utilisées dans ce système. Bitcoin fait face au même arbitrage.

## Mes bitcoins sont-ils en danger ?

Cela dépend de la visibilité de votre clé publique. La plupart des adresses n'affichent qu'une empreinte (un hachage) de la clé, et la clé elle-même n'apparaît sur la blockchain que lorsque vous dépensez depuis cette adresse. Cela crée deux situations :

- **Clé déjà visible (« au repos »).** Le format d'adresse le plus ancien, les pièces restées sur des adresses déjà utilisées pour dépenser (réutilisation d'adresse) et les adresses Taproot (qui commencent par bc1p) affichent toutes la clé. Un attaquant doté d'un ordinateur quantique pourrait s'y attaquer sans se presser.
- **Clé révélée à la dépense (« à la dépense »).** Quand vous envoyez une transaction, votre clé devient publique pendant les quelques minutes qui précèdent sa confirmation dans un bloc. Une future machine assez rapide pourrait tenter de forger une transaction concurrente pendant ce laps de temps. Masquer les clés ne règle pas ce problème ; seules de nouvelles signatures le règlent.

Les estimations disponibles indiquent qu'environ **30 % de tous les bitcoins** se trouvent derrière des clés déjà visibles. Les études comptent différemment : certaines n'incluent que le format le plus ancien (environ 1,6 million de BTC), d'autres incluent les adresses réutilisées (environ 6 millions de BTC). La réutilisation représente à elle seule une large part, et cette part peut être réduite par de meilleures habitudes, sans rien changer à Bitcoin.

**Ce que vous pouvez faire dès aujourd'hui :** inutile de paniquer. Utilisez un portefeuille qui vous donne une nouvelle adresse pour chaque paiement reçu, évitez de renvoyer des pièces vers une adresse depuis laquelle vous avez déjà dépensé, et maintenez votre logiciel de portefeuille à jour. Quand le réseau adoptera des adresses résistantes aux ordinateurs quantiques, y transférer vos pièces sera la principale protection.

## Ce que propose l'étude

**Pourquoi ne pas simplement agrandir le cadenas ?** C'est l'idée évidente, et l'étude l'examine en premier. Face à un ordinateur quantique, elle échoue : faire passer Bitcoin à une courbe de 384 bits au lieu de 256 n'augmenterait l'exigence que d'environ 1,5 fois en qubits, une petite marche plutôt qu'un mur. Une courbe plus grande garde pourtant une valeur, pour une autre raison. Elle conserve des fonctions auxquelles les nouvelles signatures résistantes renoncent, et elle élargit la marge face aux attaques classiques rapportées en décembre 2026. L'étude la traite comme un pont optionnel pendant la transition, jamais comme la réponse.

L'étude distingue plutôt trois tâches qui demandent des outils différents :

| Tâche | Ce que cela signifie concrètement | État |
| --- | --- | --- |
| 1. Masquer les clés | Un nouveau type d'adresse (proposition BIP-360, « P2MR ») qui garde la clé publique hors de vue jusqu'à ce que la pièce soit dépensée | Proposé, non activé |
| 2. Signer de façon sûre face aux ordinateurs quantiques | De nouveaux types de signatures que les ordinateurs quantiques ne peuvent pas falsifier. L'étude privilégie les **signatures fondées sur le hachage**, construites avec les mêmes briques simples auxquelles Bitcoin fait déjà confiance | Propositions à l'étude |
| 3. Planifier la transition | Les portefeuilles peuvent exiger l'ancienne et la nouvelle signature pendant la transition et conserver des voies de dépense de secours ; la communauté doit décider du sort des pièces qui ne seront jamais déplacées | Décision ouverte de la communauté |

La troisième tâche comprend la question la plus difficile : que faire des pièces dont les propriétaires ne mettront jamais à jour leur portefeuille, y compris des pièces anciennes peut-être perdues ? Les options vont de ne rien faire, à limiter la vitesse à laquelle ces pièces peuvent être dépensées, jusqu'à les geler après un long délai, avec un moyen pour les vrais propriétaires de prouver leur possession. L'étude présente ces options avec leurs avantages et inconvénients ; elle ne tranche pas à la place de la communauté.

**D'autres vont dans le même sens.** En décembre 2026, un groupe de contributeurs de Bitcoin Core a publié, pour discussion, une conception qui suit la même ligne : des clés masquées, avec des signatures fondées sur le hachage (SHRINCS) comme protection contre les ordinateurs quantiques. Il s'agit encore d'une discussion, pas d'un code terminé.

## Le compromis : l'espace dans les blocs

Les signatures sûres face aux ordinateurs quantiques sont bien plus volumineuses que celles d'aujourd'hui. Un bloc Bitcoin a une taille limite fixe : des transactions plus lourdes signifient moins de transactions par bloc et, quand la demande est forte, des frais plus élevés.

| Type de dépense | Taille par rapport à aujourd'hui | Transactions simples par bloc |
| --- | --- | --- |
| Aujourd'hui (Taproot) | 1× | environ 6 500 |
| Option sûre la plus compacte étudiée | environ 1,9× | environ 3 400 |
| Option fondée sur le hachage privilégiée par l'étude | environ 6× | environ 1 100 |
| Plus grande option fondée sur le hachage normalisée | environ 14× | environ 470 |

L'option la plus compacte oblige le portefeuille à tenir un compte précis du nombre d'utilisations de chaque clé ; une erreur, comme restaurer une ancienne sauvegarde, pourrait permettre à un attaquant de falsifier des signatures. L'étude traite cela comme un risque à tester avant toute utilisation à grande échelle.

## Pourquoi commencer maintenant

Bitcoin évolue lentement, par conception : tout changement de règles exige un large accord entre développeurs, opérateurs de nœuds, mineurs et utilisateurs. Les deux dernières grandes mises à jour montrent le rythme. Pour Taproot, environ 13 mois se sont écoulés entre le code final et l'activation en novembre 2021, après des années de travail de conception, et l'adoption du nouveau type d'adresse s'est poursuivie pendant des années. Une mise à jour quantique ajoute deux étapes qu'aucune des précédentes n'avait : choisir un nouveau schéma de signature et déplacer des millions de pièces existantes. L'un des coauteurs de la proposition BIP-360 a estimé à environ sept ans la durée de la mise à jour complète.

Les clés déjà visibles le restent. Si le travail ne commence qu'une fois qu'une machine capable est annoncée, ces pièces resteraient exposées pendant toute la migration.

## Ce que l'étude n'affirme pas

- Elle ne prédit pas quand un ordinateur quantique capable existera.
- Ce n'est pas un conseil en investissement, et elle ne dit pas s'il faut acheter, conserver ou vendre.
- Les propositions qu'elle examine sont des brouillons et des travaux de recherche, pas des règles activées, et aucune n'a de date d'activation.
- Elle n'a mené ni expériences ni mesures de performance propres ; ses chiffres proviennent des sources citées et d'un petit modèle reproductible fourni en annexe.
- Elle ne tient pas pour établie l'attaque classique rapportée en décembre 2026 ; elle la traite comme une possibilité qui raccourcirait le calendrier sans changer quelles signatures survivent.

## Glossaire

| Terme | Sens simple |
| --- | --- |
| Clé privée | Le secret qui vous permet de dépenser vos pièces |
| Clé publique | Dérivée de la clé privée ; permet aux autres de vérifier vos signatures |
| Signature numérique | Preuve, jointe à une transaction, que le propriétaire l'a approuvée |
| Hachage | Une courte empreinte d'une donnée ; facile à calculer, pratiquement impossible à inverser |
| Réutilisation d'adresse | Recevoir sur une adresse depuis laquelle vous avez déjà dépensé, ce qui laisse sa clé visible |
| Qubit / qubit logique | L'unité de base d'un ordinateur quantique / un groupe de qubits physiques avec correction d'erreurs |
| Soft fork | Une modification rétrocompatible des règles de Bitcoin, adoptée par le réseau |
| BIP | Bitcoin Improvement Proposal, le format utilisé pour proposer des changements |
| Espace dans les blocs | La place limitée de chaque bloc ; les transactions plus lourdes en occupent davantage |

## Comment lire l'étude complète

L'étude complète est technique et rédigée en anglais, mais elle suit le même ordre que ce guide :

| Si vous voulez savoir | Lisez |
| --- | --- |
| Un résumé de la thèse en une page | Page 2, « Thesis at a glance » |
| Comment l'étude évalue les preuves et définit les termes clés | Section 1 |
| Ce dont un ordinateur quantique aurait besoin, les attaques classiques rapportées et à quoi sert vraiment une courbe plus grande | Section 2 |
| Combien de pièces sont exposées et pourquoi les estimations divergent | Section 3 |
| Quelles signatures sûres existent et leurs compromis | Section 4 |
| L'architecture proposée | Section 5 |
| Le coût en espace dans les blocs | Section 6 |
| Les calendriers et les options pour les pièces jamais déplacées | Section 7 |
| Les risques, les questions ouvertes et les recherches encore nécessaires | Section 8 |
| Ce qui a changé d'une version à l'autre | Section 9 |

Chaque affirmation clé de l'étude renvoie à sa source dans le tableau des références, à la fin.
