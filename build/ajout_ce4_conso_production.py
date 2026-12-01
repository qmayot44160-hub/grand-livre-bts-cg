# -*- coding: utf-8 -*-
"""CEJM thème 4 : ajoute la leçon « Ch. 2 · L'impact du numérique sur les modes de consommation et de
production » (cours fourni par Quentin), sa fiche t4c5, ses questions et ses cartes.
Les leçons 2 à 11 du cours ce4 deviennent 3 à 12 (LES_MIG v2) ; les chapitres 2 à 4 du thème 4 prennent
les numéros 3 à 5 pour suivre le cours du professeur.
Usage : python3 build/ajout_ce4_conso_production.py build/source.html"""
import json, re, sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()
if '"id": "t4c5"' in s:
    sys.exit("déjà appliqué")

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

dec = json.JSONDecoder()
js = lambda o: json.dumps(o, ensure_ascii=False)

LECON = """## Thème 4 · Ch. 2 · L'impact du numérique sur les modes de consommation et de production

> **À savoir**
>
> Cette leçon suit le cours de ton professeur (thème 4, chapitre 2), avec ses exemples.

Le numérique fait passer le consommateur de la **propriété** à l'**usage**. Les entreprises l'ont aussi intégré dans leur production pour gagner en **flexibilité** et en **réactivité**. Enfin, elles inventent de nouveaux **modèles économiques**, qui changent leur structure de coûts.

> **Idée clé**
>
> Côté consommation : économie d'usage, métavers, économie collaborative. Côté production : IA et qualité prédictive, nouvelles compétences, télétravail. Côté modèles économiques : freemium, abonnement, free to play, plateforme collaborative, yield management.

### I. L'impact du numérique sur les modes de consommation

**A. L'économie d'usage**

L'**économie d'usage** (ou **économie de la fonctionnalité**) est un modèle où l'**usage** d'un bien ou d'un service prime sur sa **possession**. Au lieu d'acheter un produit pour en devenir propriétaire, le client paie pour l'utiliser pendant un certain temps ou selon un certain volume d'usage. Il répond ainsi à son besoin sans supporter les coûts, la gestion ou l'obsolescence liés à la propriété.

Ses caractéristiques :

- on loue, on partage ou on s'abonne plutôt que d'acheter ;
- l'entreprise **reste propriétaire** du bien et en assure l'entretien ;
- le client ne paie que pour la **durée ou l'intensité** d'utilisation ;
- c'est souvent une logique plus durable, qui réduit la production inutile.

> **Exemples**
>
> - Vélos ou trottinettes en libre-service (Lime, Vélib') : on paie à la minute.
> - Impression en entreprise : au lieu d'acheter l'imprimante, on paie un abonnement mensuel au prestataire, qui fournit le matériel et assure la maintenance.
> - Netflix, Spotify ou Deezer : on paie l'accès aux contenus sans jamais les posséder.

En résumé, dans l'économie d'usage, **on achète la fonction, pas l'objet**. Internet facilite ce mode de consommation grâce aux plateformes qui proposent un grand choix de produits en location à des clients connectés, et les applications le rendent plus accessible encore.

**B. La place du métavers dans nos modes de consommation**

Le **métavers** est un environnement numérique en 3D, permanent et partagé, dans lequel les utilisateurs évoluent sous forme d'**avatars** et vivent des expériences proches du jeu vidéo. Le consommateur ne se contente plus de consulter un site marchand : il se déplace dans un espace virtuel, découvre et essaie des produits, achète et échange avec d'autres visiteurs, comme dans un magasin. De grandes marques y sont présentes : Nike, Ralph Lauren, Zara…

> **Exemple : Nike**
>
> - Nikeland, lancé en 2021 sur Roblox : un espace 3D où l'on crée son avatar, joue à des mini-jeux, explore des mondes et échange avec d'autres joueurs.
> - Par sa filiale RTFKT, Nike a vendu des chaussures virtuelles et des NFT (les « CryptoKicks ») que l'on peut posséder, échanger et utiliser sur certaines plateformes.
> - La marque crée un nouveau marché : des biens immatériels vendus à un prix réel, qui prolongent l'expérience de la marque.
> - Jeu, dimension sociale et shopping réunis dans une seule expérience, qui renforce l'engagement des jeunes publics.

Après l'enthousiasme de 2021-2022, le métavers reste une **économie fragile** :

| Limite | Explication |
| --- | --- |
| Accès limité | Les casques de réalité virtuelle sont coûteux ; beaucoup d'utilisateurs y vont simplement par un écran |
| Modèle économique incertain | Les biens virtuels (NFT, vêtements d'avatar) dépendent des modes et de la spéculation ; leur valeur peut s'effondrer |
| Plateformes fermées | Chaque marque dépend d'une plateforme (Roblox, Fortnite) qui fixe ses règles ; un bien acheté dans un univers ne sert pas toujours dans un autre |
| Risques juridiques et éthiques | Données personnelles, propriété réelle des biens numériques, contrefaçon, protection des mineurs |
| Intérêt qui retombe | Plusieurs marques ont réduit ou abandonné leurs projets, faute de rentabilité immédiate |

Le métavers est donc surtout, pour l'instant, un **outil de communication et de fidélisation** plutôt qu'une source majeure de chiffre d'affaires.

**C. L'économie collaborative**

L'**économie collaborative** est un modèle fondé sur l'**échange et le partage entre particuliers**. Ses adeptes y cherchent un intérêt économique, de la flexibilité, des services pratiques, et aussi de nouvelles expériences. Les plateformes Internet ont accéléré ces modes de consommation. D'abord réservée aux particuliers, elle gagne les **professionnels**, qui y trouvent eux aussi un intérêt économique, par exemple pour rentabiliser du matériel inutilisé.

| Pour les particuliers | Pour les professionnels |
| --- | --- |
| Airbnb : des particuliers louent leur logement | Coworking : des indépendants et petites entreprises partagent des espaces de travail (WeWork, Spaces) |
| BlaBlaCar : des conducteurs proposent des places dans leur voiture | Partage de matériel : location ou prêt de machines, camions, outils (ShareMat pour le BTP, Kamasys pour l'agriculture) |
| Vinted, Leboncoin : vente ou échange d'objets d'occasion | Services entre pros : Malt met en relation des freelances et des entreprises pour des missions ponctuelles |

### II. L'impact du numérique sur les modes de production

**A. Les technologies numériques dans la production**

Les technologies numériques remettent en cause le fonctionnement de l'entreprise, répartissent autrement les tâches et font naître de nouvelles compétences. L'**intelligence artificielle** devient incontournable là où des dispositifs surveillent les opérations : elle renforce la productivité.

Elle sert de plus en plus à l'inspection visuelle des produits pour détecter les défauts : c'est la **qualité prédictive**, qui consiste à **anticiper les défauts** et garantir la qualité avant qu'un problème survienne, en traitant d'énormes volumes de données (capteurs, historiques de production, données clients). Concrètement, l'IA peut :

1. **détecter les signaux faibles** : de petites variations (température, vibration, pression) qui précèdent une non-conformité ;
2. **prédire la qualité finale** d'un produit en analysant les conditions de fabrication en temps réel ;
3. **recommander des ajustements** en temps réel (réglage d'une machine, modification de paramètres) ;
4. **automatiser le contrôle qualité** grâce à la vision par ordinateur, qui repère des défauts invisibles à l'œil humain.

> **Exemples**
>
> - Automobile : détection automatique de défauts sur des pièces usinées par caméra et IA.
> - Agroalimentaire : contrôle de la forme, de la couleur et de la taille des produits sur la chaîne.
> - Aéronautique : prévision des défaillances à partir des historiques de maintenance.
> - Chimie et pharmacie : prédiction de la qualité d'un lot selon les conditions du procédé.

Les avantages : moins de produits défectueux, moins de coûts de non-qualité (retours, litiges), un meilleur pilotage de la production, une amélioration continue fondée sur les données, des contrôles plus rapides et plus fiables. La gestion de la qualité passe d'une logique **réactive** (corriger après coup) à une logique **prédictive** (agir avant).

C'est un levier de l'**industrie 4.0**, la quatrième révolution industrielle, marquée par l'intégration massive des technologies numériques dans la production, pour des usines plus intelligentes, connectées et flexibles.

**B. Les effets du numérique sur les qualifications et les compétences**

Les entreprises peinent à recruter des spécialistes des nouvelles technologies : il existe un **décalage** entre leurs besoins et l'offre de formation, encore récente. De nouveaux métiers apparaissent, d'autres évoluent, et **tous les salariés**, quel que soit leur niveau, sont touchés. Le **statut** des travailleurs change aussi.

| Situation | Exemples |
| --- | --- |
| Métiers émergents | Développeur IA ou data scientist (modèles prédictifs, pénurie de profils, bac + 5) ; spécialiste en cybersécurité (forte tension, nouveaux risques avec le cloud et le télétravail) |
| Métiers traditionnels qui évoluent | Technicien de maintenance : il gère aussi des systèmes automatisés, pilotés par IA ou capteurs connectés, d'où une formation continue ; agent logistique : logiciels de gestion d'entrepôt (WMS), robots de picking, QR codes |
| Tous les salariés concernés | Commerciaux : outils de gestion de la relation client (CRM, comme Salesforce) et canaux digitaux, rôle plus axé sur le conseil ; assistants administratifs : moins de tâches répétitives, gestion d'outils (ERP, planning collaboratif, outils RH en ligne) |
| Statut des travailleurs | Indépendants des plateformes (chauffeurs Uber, livreurs Deliveroo, freelances Malt ou Upwork) : pas de contrat de travail classique, souvent auto-entrepreneurs, plus de précarité ; l'entreprise devient une plateforme et non un employeur direct |

**C. Le développement du télétravail**

Les outils numériques permettent de travailler à distance, de communiquer et de collaborer plus efficacement.

| Avantages | Inconvénients |
| --- | --- |
| Meilleure productivité et moindre coût pour l'employeur | Hyperconnexion |
| Moins de trajets et meilleure qualité de vie pour le salarié | Frontière difficile entre vie personnelle et vie professionnelle |
| Impact globalement positif sur l'environnement | Isolement ; à terme, productivité en baisse si le management n'est pas adapté pour garder la cohésion d'équipe à distance |

### III. L'impact du numérique sur les modèles économiques

**1. Le modèle économique**

Le **modèle économique** (business model) décrit comment une entreprise **crée, délivre et capte de la valeur** : ce qu'elle vend, à qui, comment, et comment cela génère des revenus. Il répond à six questions : l'offre, les clients, les canaux de vente, les sources de revenus (abonnement, vente directe, publicité…), les coûts et les partenaires clés.

> **Exemple : Uber**
>
> - Offre : transport de personnes via une appli. Clients : des particuliers.
> - Revenus : une commission sur chaque course. Canal : l'application mobile.
> - Coûts : développement de l'appli, marketing, service client. Partenaires : les chauffeurs, les sociétés de paiement.

**2. Le business plan**

Une fois défini, le modèle économique est détaillé et **chiffré** dans le **business plan**, qui sert à structurer le projet, montrer sa faisabilité et convaincre des investisseurs ou des banques. Il présente : la **proposition de valeur** (ce que l'entreprise apporte, en quoi elle se distingue), le **client ciblé**, les **partenaires**, les **canaux de distribution**, les **sources de revenus** et la **structure des coûts**.

**3. Les principaux modèles économiques du numérique**

| Modèle | Principe | Exemple |
| --- | --- | --- |
| Freemium | Un service gratuit, et des fonctions payantes en premium ; on attire beaucoup d'utilisateurs gratuits pour en convertir une partie en payants | Canva : modèles de base gratuits, version pro avec images premium, outils avancés et travail collaboratif |
| Abonnement | Un bien ou un service fourni régulièrement contre une somme souvent mensuelle | Netflix : accès illimité, sans engagement long |
| Free to play | Jeu téléchargeable gratuitement, financé par les achats intégrés (in-app purchases) : des micropaiements d'impulsion pour avancer | Candy Crush Saga : vies supplémentaires, boosters |
| Économie collaborative | La plateforme met les parties en relation directe et se rémunère par des commissions et des frais | Airbnb, BlaBlaCar |
| Yield management | Tarification flexible selon la demande et l'offre disponible : prix élevés quand la demande dépasse l'offre, promotions dans le cas contraire | Hôtels : prix plus élevés en haute saison et le week-end, offres pour réservation anticipée ou de dernière minute, prix ajustés au taux d'occupation ; transports |

> **Erreurs fréquentes**
>
> - Confondre économie d'usage et économie collaborative : dans l'usage, une entreprise reste propriétaire et loue la fonction ; dans le collaboratif, des particuliers échangent entre eux via une plateforme.
> - Présenter le métavers comme un grand succès commercial : c'est surtout un outil de communication et de fidélisation, à l'économie fragile.
> - Confondre modèle économique et business plan : le business plan détaille et chiffre le modèle.
> - Confondre freemium (service gratuit et options payantes) et free to play (jeu gratuit, achats intégrés).

> **À retenir**
>
> - Économie d'usage : on achète la fonction, pas l'objet (Vélib', imprimante en abonnement, Netflix).
> - Métavers : Nikeland et les CryptoKicks ; économie fragile, surtout un outil de fidélisation.
> - Économie collaborative : partage entre particuliers (Airbnb, BlaBlaCar, Vinted), puis entre professionnels (coworking, ShareMat, Malt).
> - IA et qualité prédictive : signaux faibles, prédiction, ajustements, vision par ordinateur ; industrie 4.0.
> - Compétences : métiers émergents, métiers qui évoluent, tous les salariés concernés, travailleurs des plateformes.
> - Télétravail : productivité et qualité de vie, mais hyperconnexion et isolement.
> - Modèles : freemium, abonnement, free to play, collaboratif, yield management.

"""
assert "—" not in LECON

# 1) leçon, juste après la leçon 1 du thème 4
i = s.find("const COURS = {")
k = s.find('"ce4": "', i)
txt, end = dec.raw_decode(s, k + 7)
a2 = txt.index("## Thème 4 · Ch. 2 · Le contrat et la preuve électroniques")
txt = txt[:a2] + LECON + txt[a2:]
for old, new in (("## Thème 4 · Ch. 4 · Le numérique et le management", "## Thème 4 · Ch. 5 · Le numérique et le management"),
                 ("## Thème 4 · Ch. 3 · La protection des données", "## Thème 4 · Ch. 4 · La protection des données"),
                 ("## Thème 4 · Ch. 2 · Le contrat et la preuve", "## Thème 4 · Ch. 3 · Le contrat et la preuve")):
    assert txt.count(old) == 1, old
    txt = txt.replace(old, new)
assert len(re.findall(r"(?m)^## ", txt)) == 12
s = s[:k + 7] + js(txt) + s[end:]

# 2) migration, liens leçon -> fiche
rep('const LES_MIG = {', 'const LES_MIG = {"ce4": [{"v": 2, "m": {"2": 3, "3": 4, "4": 5, "5": 6, "6": 7, "7": 8, "8": 9, "9": 10, "10": 11, "11": 12}}], ')
rep('ce4: [["t4c1"], ["t4c2"],', 'ce4: [["t4c1"], ["t4c5"], ["t4c2"],')

# 3) fiche t4c5, placée juste après t4c1
FICHE = {"id": "t4c5", "cat": "ce", "src": "cejm2", "th": "ce:4", "n": 5,
 "title": "L'impact du numérique sur les modes de consommation et de production",
 "idee": "Le numérique fait passer de la propriété à l'usage (économie d'usage, collaborative, métavers), transforme la production (IA et qualité prédictive, nouvelles compétences, télétravail) et fait naître de nouveaux modèles économiques (freemium, abonnement, free to play, plateforme collaborative, yield management).",
 "sections": [
  {"h": "Les définitions", "b": [
   ["d", "Économie d'usage (ou de la fonctionnalité)", "Modèle où l'usage d'un bien prime sur sa possession : le client paie pour utiliser, l'entreprise reste propriétaire et entretient le bien."],
   ["d", "Métavers", "Environnement numérique en 3D, permanent et partagé, où les utilisateurs évoluent sous forme d'avatars."],
   ["d", "Économie collaborative", "Modèle fondé sur l'échange et le partage entre particuliers, via des plateformes ; elle gagne aussi les professionnels."],
   ["d", "Qualité prédictive", "Usage de l'IA pour anticiper les défauts et garantir la qualité avant qu'un problème survienne."],
   ["d", "Industrie 4.0", "Quatrième révolution industrielle : intégration massive du numérique dans la production pour des usines intelligentes, connectées et flexibles."],
   ["d", "Modèle économique (business model)", "Façon dont l'entreprise crée, délivre et capte de la valeur : offre, clients, canaux, revenus, coûts, partenaires."],
   ["d", "Business plan", "Document qui détaille et chiffre le modèle économique pour montrer la faisabilité du projet et convaincre investisseurs et banques."]]},
  {"h": "Les nouveaux modes de consommation", "b": [
   ["t", ["Mode", "Principe", "Exemples"], [
    ["Économie d'usage", "On achète la fonction, pas l'objet ; paiement à la durée ou à l'intensité", "Lime, Vélib', imprimante en abonnement, Netflix, Spotify, Deezer"],
    ["Métavers", "Visiter, essayer, acheter et échanger dans un monde virtuel en 3D", "Nikeland sur Roblox, chaussures virtuelles et NFT CryptoKicks"],
    ["Économie collaborative", "Partage et échange entre particuliers, puis entre pros", "Airbnb, BlaBlaCar, Vinted ; coworking, ShareMat, Kamasys, Malt"]]],
   ["w", "Le métavers reste une économie fragile (matériel coûteux, valeur spéculative des biens virtuels, plateformes fermées, risques juridiques, intérêt qui retombe) : c'est surtout un outil de communication et de fidélisation."]]},
  {"h": "Les nouveaux modes de production", "b": [
   ["l", ["IA et qualité prédictive : détecter les signaux faibles, prédire la qualité finale, recommander des ajustements, automatiser le contrôle par vision par ordinateur.",
          "Avantages : moins de défauts et de coûts de non-qualité, meilleur pilotage, amélioration continue ; on passe d'une logique réactive à une logique prédictive.",
          "Compétences : pénurie de spécialistes (data scientist, cybersécurité), métiers qui évoluent (maintenance, logistique), tous les salariés concernés (CRM pour les commerciaux, ERP pour les assistants).",
          "Statut : travailleurs des plateformes (Uber, Deliveroo, Malt), souvent auto-entrepreneurs, plus précaires."]],
   ["t", ["Télétravail : avantages", "Télétravail : inconvénients"], [
    ["Productivité, moindre coût pour l'employeur", "Hyperconnexion"],
    ["Moins de trajets, meilleure qualité de vie", "Frontière floue entre vie pro et vie perso"],
    ["Impact positif sur l'environnement", "Isolement, perte de cohésion sans management adapté"]]]]},
  {"h": "Les nouveaux modèles économiques", "b": [
   ["t", ["Modèle", "Principe", "Exemple"], [
    ["Freemium", "Service gratuit, fonctions premium payantes", "Canva"],
    ["Abonnement", "Paiement régulier pour un accès", "Netflix"],
    ["Free to play", "Jeu gratuit, achats intégrés", "Candy Crush Saga"],
    ["Économie collaborative", "Commission sur la mise en relation", "Airbnb, BlaBlaCar"],
    ["Yield management", "Prix ajustés selon la demande et l'offre disponible", "Hôtels, transports"]]],
   ["ex", "le modèle économique d'Uber", ["Offre : transport via une appli ; clients : particuliers.", "Revenus : commission sur chaque course ; canal : appli mobile.", "Coûts : développement, marketing, service client ; partenaires : chauffeurs, sociétés de paiement."]]]},
  {"h": "Les pièges", "b": [
   ["trap", "Confondre économie d'usage (une entreprise loue la fonction) et économie collaborative (des particuliers échangent via une plateforme)."],
   ["trap", "Confondre freemium (service gratuit et options payantes) et free to play (jeu gratuit, achats intégrés)."],
   ["trap", "Confondre modèle économique et business plan : le business plan chiffre le modèle."]]}],
 "points": ["Économie d'usage : on achète la fonction, pas l'objet.",
            "Métavers : outil de fidélisation, économie fragile.",
            "Économie collaborative : particuliers puis professionnels.",
            "IA et qualité prédictive : passer du réactif au prédictif ; industrie 4.0.",
            "Freemium, abonnement, free to play, collaboratif, yield management."]}
assert "—" not in js(FICHE)
m = re.search(r'\{"id": ?"t4c1"', s)
_, e1 = dec.raw_decode(s, m.start())
s = s[:e1] + ", " + js(FICHE) + s[e1:]

# 4) questions et cartes
C = "t4c5"
QS = [
 ["Dans l'économie d'usage, le client…", ["Paie pour utiliser un bien sans en devenir propriétaire", "Achète le bien et le revend ensuite", "Échange gratuitement des biens avec d'autres particuliers", "Devient copropriétaire du bien"], "On achète la fonction, pas l'objet : l'entreprise reste propriétaire et entretient le bien."],
 ["Dans l'économie d'usage, qui assure l'entretien du bien ?", ["L'entreprise, qui en reste propriétaire", "Le client", "L'État", "Une plateforme collaborative"], "L'entreprise conserve la propriété du bien et en assure l'entretien."],
 ["Une entreprise paie un abonnement mensuel à un prestataire qui lui fournit les imprimantes et en assure la maintenance. C'est un exemple…", ["D'économie d'usage", "D'économie collaborative", "De free to play", "De yield management"], "Elle paie l'usage de l'imprimante, pas sa possession."],
 ["L'économie d'usage est aussi appelée…", ["Économie de la fonctionnalité", "Économie collaborative", "Économie de plateforme", "Économie circulaire fermée"], "Économie d'usage et économie de la fonctionnalité désignent le même modèle."],
 ["Le métavers est…", ["Un environnement numérique en 3D, permanent et partagé, où l'on évolue sous forme d'avatar", "Un site marchand classique", "Un réseau social professionnel", "Un logiciel de comptabilité"], "Le consommateur peut s'y déplacer, essayer, acheter et échanger avec d'autres visiteurs."],
 ["Nikeland, lancé par Nike en 2021, se trouve sur la plateforme…", ["Roblox", "Fortnite", "Instagram", "Amazon"], "Un espace 3D où l'on crée son avatar, joue à des mini-jeux et échange avec d'autres joueurs."],
 ["Selon le cours, le métavers est aujourd'hui surtout…", ["Un outil de communication et de fidélisation", "Une source majeure de chiffre d'affaires", "Un moyen de réduire les coûts de production", "Un outil de recrutement"], "L'économie du métavers reste fragile : accès limité, valeur spéculative, plateformes fermées, intérêt qui retombe."],
 ["Laquelle de ces limites du métavers concerne les « plateformes fermées » ?", ["Un bien acheté dans un univers ne peut pas toujours être utilisé dans un autre", "Les casques de réalité virtuelle sont coûteux", "La valeur des NFT peut s'effondrer", "Il faut protéger les mineurs"], "Chaque marque dépend d'une plateforme (Roblox, Fortnite) qui fixe ses propres règles."],
 ["L'économie collaborative repose d'abord sur…", ["L'échange et le partage entre particuliers", "La location par une entreprise propriétaire", "La vente en magasin", "Les subventions publiques"], "Airbnb, BlaBlaCar, Vinted : des particuliers échangent via des plateformes."],
 ["Une plateforme comme ShareMat, qui permet à des entreprises du BTP de louer ou prêter leur matériel, relève…", ["De l'économie collaborative entre professionnels", "Du free to play", "De la qualité prédictive", "Du yield management"], "L'économie collaborative gagne les professionnels, qui rentabilisent leur matériel inutilisé."],
 ["La qualité prédictive consiste à…", ["Anticiper les défauts grâce à l'IA avant qu'un problème survienne", "Contrôler chaque produit à la main en fin de chaîne", "Rembourser les clients mécontents", "Prévoir les ventes de l'année suivante"], "On passe d'une logique réactive (corriger après coup) à une logique prédictive."],
 ["Repérer de petites variations de température, de vibration ou de pression qui précèdent une non-conformité, c'est…", ["Détecter les signaux faibles", "Recommander des ajustements", "Automatiser la paie", "Faire du yield management"], "C'est la première des quatre actions de l'IA en qualité prédictive."],
 ["L'industrie 4.0 désigne…", ["La quatrième révolution industrielle, avec l'intégration massive du numérique dans la production", "Une norme de qualité ISO", "Une usine sans salariés", "Le passage à la machine à vapeur"], "Elle vise des usines plus intelligentes, connectées et flexibles."],
 ["Lequel de ces avantages n'est PAS cité pour la qualité prédictive ?", ["La hausse du prix de vente", "Moins de produits défectueux", "La réduction des coûts de non-qualité", "Un meilleur pilotage de la production"], "Les avantages portent sur la qualité, les coûts de non-qualité, le pilotage et la fiabilité des contrôles."],
 ["Un commercial doit désormais maîtriser un outil de gestion de la relation client appelé…", ["CRM", "WMS", "ERP", "NFT"], "CRM (comme Salesforce) pour les commerciaux ; WMS pour la gestion d'entrepôt ; ERP pour la gestion intégrée."],
 ["Les chauffeurs Uber ou les livreurs Deliveroo travaillent généralement…", ["Sans contrat de travail classique, souvent comme auto-entrepreneurs", "En CDI auprès de la plateforme", "Comme fonctionnaires", "En contrat d'apprentissage"], "L'entreprise devient une plateforme, pas un employeur direct : plus de précarité."],
 ["Lequel est un inconvénient du télétravail cité par le cours ?", ["L'hyperconnexion", "Plus de trajets", "Un coût plus élevé pour l'employeur", "Un impact négatif sur l'environnement"], "Inconvénients : hyperconnexion, frontière floue entre vie pro et vie perso, isolement, perte de cohésion."],
 ["Le modèle économique d'une entreprise décrit…", ["Comment elle crée, délivre et capte de la valeur", "Uniquement son organigramme", "Ses comptes annuels", "Son règlement intérieur"], "Offre, clients, canaux, revenus, coûts, partenaires."],
 ["Le document qui détaille et chiffre le modèle économique pour convaincre investisseurs et banques est…", ["Le business plan", "Le bilan", "Le compte de résultat", "Le contrat de travail"], "Le business plan structure le projet, montre sa faisabilité et sert à convaincre."],
 ["Dans le modèle économique d'Uber, les revenus proviennent…", ["D'une commission sur chaque course", "De la vente de voitures", "D'un abonnement des chauffeurs à l'État", "De la publicité à la télévision"], "Uber se rémunère par une commission prélevée sur chaque course."],
 ["Canva propose des modèles gratuits et une version pro payante avec des outils avancés. C'est le modèle…", ["Freemium", "Free to play", "Yield management", "Économie d'usage"], "Freemium : un service gratuit pour attirer, des fonctions premium payantes."],
 ["Un jeu téléchargeable gratuitement, financé par l'achat de vies ou de boosters, applique le modèle…", ["Free to play", "Freemium", "Abonnement", "Économie collaborative"], "Free to play : gratuit, financé par les achats intégrés (in-app purchases)."],
 ["Un hôtel qui augmente ses prix en haute saison et propose des offres de dernière minute pratique…", ["Le yield management", "Le freemium", "L'économie collaborative", "Le free to play"], "Tarification flexible selon la demande et l'offre disponible."],
 ["Avec le yield management, quand la demande dépasse l'offre, l'entreprise a intérêt à…", ["Vendre à un prix élevé et éviter les promotions", "Baisser ses prix", "Proposer des offres exceptionnelles", "Fermer la vente"], "Inversement, si l'offre dépasse la demande, elle baisse les prix ou fait des offres."],
]
FS = [
 ["Économie d'usage", "On achète la fonction, pas l'objet : on loue, partage ou s'abonne ; l'entreprise reste propriétaire et entretient le bien.", "Vélib', Lime, imprimante en abonnement, Netflix, Spotify."],
 ["Métavers", "Monde virtuel 3D, permanent et partagé, avec avatars : Nikeland sur Roblox, CryptoKicks.", "Économie fragile : surtout un outil de communication et de fidélisation."],
 ["Économie collaborative", "Échange et partage entre particuliers via des plateformes (Airbnb, BlaBlaCar, Vinted), puis entre pros (coworking, ShareMat, Malt).", ""],
 ["Qualité prédictive", "L'IA anticipe les défauts : signaux faibles, prédiction de la qualité, ajustements en temps réel, vision par ordinateur.", "Du réactif au prédictif ; levier de l'industrie 4.0."],
 ["Numérique et compétences", "Pénurie de spécialistes, métiers qui évoluent, tous les salariés concernés, travailleurs des plateformes plus précaires.", ""],
 ["Modèle économique et business plan", "Modèle : offre, clients, canaux, revenus, coûts, partenaires. Business plan : le modèle détaillé et chiffré pour convaincre.", ""],
 ["Les 5 modèles économiques du numérique", "Freemium (Canva), abonnement (Netflix), free to play (Candy Crush), collaboratif (Airbnb), yield management (hôtels).", ""],
]
for q in QS:
    assert len(q[1]) == 4 and "—" not in js(q)
qline = "Q.push(...[" + ", ".join(js(["ce", q[0], q[1], q[2], C]) for q in QS) + "]);\n"
fline = "F.push(...[" + ", ".join(js(["ce", f[0], f[1], f[2], C]) for f in FS) + "]);\n"
anchor = "\nCHAP.push(...[{\"id\": \"p2c7\""
rep(anchor, "\n" + qline + fline + anchor[1:])

open(path, "w", encoding="utf-8").write(s)
print("ok :", len(QS), "questions,", len(FS), "cartes ; ce4 passe à 12 leçons")
