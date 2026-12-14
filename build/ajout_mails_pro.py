# -*- coding: utf-8 -*-
"""BTS CG : onglet « Mails pro » dans S'entraîner. 12 situations de collaborateur comptable
(cabinet ou service comptable), vérification automatique de la forme et des éléments attendus,
mail modèle et grille d'auto-évaluation. Brouillons gardés dans S.mld.
Usage : python3 build/ajout_mails_pro.py build/source.html"""
import json, sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()
if "const MAILS = [" in s:
    sys.exit("déjà appliqué")

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

js = lambda o: json.dumps(o, ensure_ascii=False)

SIG_LEA = "Léa Martin\nCollaboratrice comptable\nCabinet Ferrand Conseil"
SIG_TB = "Thomas Blanc\nService comptable\nSAS Bati Sud"

MAILS = [
 {"id": "ml1", "cat": "p2", "title": "Réclamer des pièces avant la clôture",
  "ctx": "Tu es collaborateur comptable au cabinet Ferrand Conseil. Tu prépares le bilan au 31 décembre de la SARL Le Fournil du Port, une boulangerie gérée par M. Garcia. Il te manque les relevés bancaires de novembre et décembre, l'inventaire des stocks au 31 décembre et la facture du nouveau four (12 400 € HT, acheté en octobre). Tu as besoin de tout avant le 20 janvier.",
  "to": "M. Garcia, gérant de la SARL Le Fournil du Port (client du cabinet)",
  "cons": ["Expliquer en une phrase pourquoi tu écris", "Lister les trois pièces, une par ligne", "Donner un délai précis", "Dire comment les envoyer"],
  "chk": [["Les relevés bancaires", "relev"], ["L'inventaire des stocks", "inventaire|stock"], ["La facture du four", "four"], ["Le délai du 20 janvier", "20 janvier"]],
  "o": "Pièces à transmettre pour la clôture au 31/12",
  "b": "Bonjour Monsieur Garcia,\n\nJe prépare actuellement les comptes annuels de la SARL Le Fournil du Port au 31 décembre. Pour les finaliser, il me manque les documents suivants :\n- les relevés bancaires de novembre et décembre ;\n- l'inventaire des stocks au 31 décembre (matières premières et produits finis, avec les quantités et les prix d'achat) ;\n- la facture du four acheté en octobre (12 400 € HT).\n\nPourriez-vous me les transmettre avant le 20 janvier ? Vous pouvez les déposer sur votre espace client ou me les envoyer en réponse à ce message.\n\nCe délai nous permettra de vous présenter votre bilan dans les temps. Je reste à votre disposition pour toute question.\n\nCordialement,\n\n" + SIG_LEA,
  "crit": ["Un objet qui annonce la demande", "Le contexte en une phrase (clôture au 31 décembre)", "Les trois pièces listées clairement", "Un délai précis (20 janvier)", "Le moyen d'envoi indiqué", "Vouvoiement, formule de politesse et signature complète"]},
 {"id": "ml2", "cat": "p1", "title": "Première relance d'une facture impayée",
  "ctx": "Tu travailles au service comptable de la SAS Bati Sud. La facture n° F-2026-318 du 15 octobre (3 600 € TTC, échéance le 14 novembre), adressée à la SARL Menuiserie Roux, n'est toujours pas réglée. C'est la première relance : le ton reste courtois, on suppose un oubli.",
  "to": "Mme Roux, gérante de la SARL Menuiserie Roux (cliente)",
  "cons": ["Rappeler la facture : numéro, date, montant, échéance", "Demander le règlement poliment", "Joindre la facture", "Prévoir le cas où le paiement est déjà parti"],
  "chk": [["Le numéro de facture", "318"], ["Le montant de 3 600 €", "3[  .]?600"], ["L'échéance dépassée", "14 novembre|échéance|échu"], ["Une phrase si le paiement est déjà parti", "déjà (été )?(réglé|effectué|parti|envoyé)|entre-temps|ne pas tenir compte"]],
  "o": "Facture F-2026-318 du 15 octobre : règlement en attente",
  "b": "Madame Roux,\n\nSauf erreur de notre part, la facture n° F-2026-318 du 15 octobre 2026, d'un montant de 3 600 € TTC et arrivée à échéance le 14 novembre, n'a pas encore été réglée.\n\nIl s'agit peut-être d'un simple oubli. Nous vous remercions de bien vouloir procéder au règlement dans les meilleurs délais, par virement sur le compte indiqué sur la facture, que vous trouverez de nouveau en pièce jointe.\n\nSi le paiement a été effectué entre-temps, merci de ne pas tenir compte de ce message.\n\nNous restons à votre disposition pour toute question.\n\nCordialement,\n\n" + SIG_TB,
  "crit": ["Les références de la facture (numéro, date, montant, échéance)", "Un ton courtois (« sauf erreur », « simple oubli »)", "Une demande de règlement claire", "La facture jointe", "La phrase pour le cas où le paiement est déjà parti", "Formule de politesse et signature"]},
 {"id": "ml3", "cat": "p1", "title": "Deuxième relance, plus ferme",
  "ctx": "Dix jours après ta première relance du 24 novembre (facture F-2026-318, 3 600 € TTC, échue le 14 novembre), la Menuiserie Roux n'a ni payé ni répondu. Ta responsable te demande une relance plus ferme : règlement sous 8 jours, sinon application des pénalités de retard prévues dans vos conditions générales de vente et de l'indemnité forfaitaire de recouvrement de 40 € prévue par le Code de commerce. Tu restes ouvert à une solution si la cliente a des difficultés.",
  "to": "Mme Roux, gérante de la SARL Menuiserie Roux (cliente)",
  "cons": ["Rappeler la première relance", "Fixer un délai de 8 jours, avec la date", "Annoncer les pénalités et l'indemnité de 40 €", "Proposer d'échanger en cas de difficulté", "Rester ferme mais poli"],
  "chk": [["Le rappel de la première relance", "relance|précédent (mail|message)|déjà (relancé|écrit)"], ["Le délai de 8 jours", "8 jours|huit jours|4 décembre|12 décembre"], ["Les pénalités de retard", "pénalit"], ["L'indemnité de 40 €", "40 ?€|40 euros|quarante"]],
  "o": "Deuxième relance : facture F-2026-318 impayée",
  "b": "Madame Roux,\n\nMalgré notre relance du 24 novembre, la facture n° F-2026-318 du 15 octobre 2026, d'un montant de 3 600 € TTC et échue depuis le 14 novembre, reste impayée à ce jour.\n\nNous vous demandons de bien vouloir la régler sous 8 jours, soit au plus tard le 12 décembre. À défaut, nous appliquerons les pénalités de retard prévues dans nos conditions générales de vente, ainsi que l'indemnité forfaitaire pour frais de recouvrement de 40 € prévue par le Code de commerce.\n\nSi vous rencontrez une difficulté, n'hésitez pas à nous contacter afin que nous trouvions ensemble une solution, par exemple un échéancier.\n\nCordialement,\n\n" + SIG_TB,
  "crit": ["Le rappel de la relance précédente, avec sa date", "Un délai précis (8 jours, soit une date)", "Les conséquences annoncées : pénalités et indemnité de 40 €", "Une porte ouverte (échéancier en cas de difficulté)", "Un ton ferme, jamais agressif", "Formule de politesse et signature"]},
 {"id": "ml4", "cat": "p3", "title": "Annoncer la TVA à payer",
  "ctx": "Tu es collaborateur au cabinet Ferrand Conseil. Tu viens d'établir la déclaration de TVA (CA3) de novembre de la SAS Optique Lumière, présidée par Mme Nguyen : TVA collectée 9 840 €, TVA déductible 3 210 €, soit 6 630 € à payer. Le montant sera prélevé le 19 décembre, date limite de l'entreprise. Tu la préviens pour qu'elle ait assez sur son compte.",
  "to": "Mme Nguyen, présidente de la SAS Optique Lumière (cliente du cabinet)",
  "cons": ["Dire de quelle déclaration il s'agit", "Résumer le calcul (collectée, déductible, à payer)", "Donner la date du prélèvement", "Demander de vérifier le solde du compte"],
  "chk": [["Le mois concerné", "novembre"], ["Le montant de 6 630 €", "6[  .]?630"], ["La date du prélèvement", "19 décembre"], ["Le détail collectée et déductible", "collect|déductible"]],
  "o": "TVA de novembre : 6 630 € prélevés le 19 décembre",
  "b": "Bonjour Madame Nguyen,\n\nNous avons établi la déclaration de TVA de novembre de la SAS Optique Lumière. Elle fait apparaître :\n- TVA collectée sur vos ventes : 9 840 € ;\n- TVA déductible sur vos achats : 3 210 € ;\n- TVA nette à payer : 6 630 €.\n\nCe montant sera prélevé sur votre compte professionnel le 19 décembre. Pourriez-vous vérifier que le solde sera suffisant à cette date ? Un paiement rejeté pourrait entraîner des pénalités de retard.\n\nLe détail de la déclaration est joint à ce message. Je reste à votre disposition pour toute question.\n\nCordialement,\n\n" + SIG_LEA,
  "crit": ["Un objet qui donne l'essentiel (mois, montant, date)", "Le calcul résumé : collectée, déductible, à payer", "La date du prélèvement", "La demande de vérifier le solde, avec la raison", "La déclaration jointe", "Formule de politesse et signature"]},
 {"id": "ml5", "cat": "p2", "title": "Faire identifier des opérations en compte d'attente",
  "ctx": "En faisant le rapprochement bancaire de novembre de la SARL Le Fournil du Port, tu trouves trois opérations que tu ne sais pas enregistrer ; tu les as mises en compte d'attente (471) : un virement reçu de 1 250 € le 3 novembre (libellé « VIR M DUPONT »), un prélèvement de 89,90 € le 8 novembre (« PRLV SEPA ABONNEMENT ») et un retrait d'espèces de 400 € le 21 novembre. Tu écris à M. Garcia pour savoir à quoi elles correspondent.",
  "to": "M. Garcia, gérant de la SARL Le Fournil du Port (client du cabinet)",
  "cons": ["Expliquer d'où vient la question", "Lister chaque opération : date, libellé, montant", "Demander à quoi elles correspondent et les justificatifs", "Dire pourquoi c'est utile", "Donner un délai"],
  "chk": [["Le virement de 1 250 €", "1[  .]?250"], ["Le prélèvement de 89,90 €", "89[,.]90"], ["Le retrait de 400 €", "400"], ["Une demande de justificatifs", "justificatif|facture|pièce|ticket"]],
  "o": "Trois opérations bancaires de novembre à identifier",
  "b": "Bonjour Monsieur Garcia,\n\nEn rapprochant votre relevé bancaire de novembre de la comptabilité, je n'ai pas pu identifier les trois opérations suivantes :\n- 3 novembre : virement reçu de 1 250 € (« VIR M DUPONT ») ;\n- 8 novembre : prélèvement de 89,90 € (« PRLV SEPA ABONNEMENT ») ;\n- 21 novembre : retrait d'espèces de 400 €.\n\nPourriez-vous m'indiquer à quoi elles correspondent et, si possible, me transmettre les justificatifs (facture, contrat d'abonnement, ticket) ? Cela me permettra de les enregistrer dans le bon compte.\n\nUne réponse d'ici la fin de la semaine prochaine serait idéale.\n\nCordialement,\n\n" + SIG_LEA,
  "crit": ["Le contexte (rapprochement bancaire de novembre)", "Chaque opération avec date, libellé et montant", "Une question ouverte : à quoi correspondent-elles ?", "Une demande de justificatifs", "Un délai", "Formule de politesse et signature"]},
 {"id": "ml6", "cat": "p2", "title": "Répondre à un client mécontent",
  "ctx": "M. Garcia t'écrit, agacé : sa banque lui réclame son bilan pour un prêt et il ne l'a toujours pas reçu. Le cabinet a pris quelques jours de retard, mais il manque aussi l'inventaire des stocks que tu lui as demandé le 5 janvier. Dès réception, tu peux remettre le bilan sous 3 jours ouvrés. Le cabinet peut aussi adresser à sa banque une attestation indiquant que les comptes sont en cours d'établissement.",
  "to": "M. Garcia, gérant de la SARL Le Fournil du Port (client du cabinet)",
  "cons": ["Montrer que tu comprends sa situation", "Reconnaître le retard du cabinet, sans te justifier longuement", "Rappeler la pièce manquante sans l'accuser", "T'engager sur un délai", "Proposer une solution pour la banque"],
  "chk": [["Des excuses ou la reconnaissance du retard", "excus|regrett|désolé|retard"], ["La pièce encore attendue", "inventaire|stock"], ["Un engagement de délai", "3 jours|trois jours|dès (sa )?réception"], ["Une solution pour la banque", "attestation|banque"]],
  "o": "Votre bilan au 31 décembre : délai de remise",
  "b": "Bonjour Monsieur Garcia,\n\nJe comprends tout à fait votre inquiétude, d'autant que votre banque attend ce document pour votre prêt. Je vous prie de nous excuser pour ce retard : notre calendrier a pris quelques jours de décalage.\n\nPour finaliser votre bilan, il me manque encore l'inventaire des stocks au 31 décembre, que je vous ai demandé le 5 janvier. Dès sa réception, je m'engage à vous remettre le bilan sous 3 jours ouvrés.\n\nSi cela peut vous aider, nous pouvons aussi adresser dès maintenant à votre banque une attestation indiquant que vos comptes sont en cours d'établissement.\n\nN'hésitez pas à m'appeler si vous souhaitez en parler.\n\nCordialement,\n\n" + SIG_LEA,
  "crit": ["De l'empathie dès la première phrase", "Des excuses claires pour la part du cabinet", "La pièce manquante rappelée de façon factuelle, sans reproche", "Un engagement de délai précis", "Une solution concrète (attestation pour la banque)", "Un ton calme, formule de politesse et signature"]},
 {"id": "ml7", "cat": "p3", "title": "Refuser de passer une dépense personnelle en charge",
  "ctx": "Mme Nguyen, présidente de la SAS Optique Lumière, te transmet la facture d'un téléviseur à 1 290 € TTC installé dans sa maison et te demande de « le passer en charges de la société ». Une dépense privée n'est pas engagée dans l'intérêt de l'entreprise : la comptabiliser exposerait la société à un redressement en cas de contrôle et la dirigeante à un risque d'abus de biens sociaux. Si l'achat a été payé avec la carte de la société, la solution est que Mme Nguyen rembourse la société.",
  "to": "Mme Nguyen, présidente de la SAS Optique Lumière (cliente du cabinet)",
  "cons": ["Remercier pour l'envoi", "Refuser clairement", "Expliquer simplement pourquoi (intérêt de l'entreprise, risques)", "Proposer une solution", "Rester respectueux : c'est une cliente"],
  "chk": [["Un refus clair", "ne (peut|pouvons|pourrons|pourrai|peux) pas|impossible|pas possible"], ["La raison : l'intérêt de l'entreprise", "intérêt de (l'entreprise|la société)|usage (privé|personnel)|professionnel"], ["Le risque encouru", "redressement|contrôle|abus de biens|risque"], ["La solution du remboursement", "rembours"]],
  "o": "Facture du téléviseur : traitement comptable",
  "b": "Bonjour Madame Nguyen,\n\nJe vous remercie pour la facture du téléviseur que vous m'avez transmise.\n\nMalheureusement, nous ne pouvons pas l'enregistrer en charge de la société. Pour être déductible, une dépense doit être engagée dans l'intérêt de l'entreprise ; un équipement installé à votre domicile pour un usage privé ne l'est pas. Le comptabiliser exposerait la société à un redressement en cas de contrôle fiscal, et vous-même à un risque pénal d'abus de biens sociaux.\n\nSi cet achat a été réglé avec la carte de la société, la solution la plus simple est que vous remboursiez les 1 290 € à la SAS : je l'enregistrerai alors sans effet sur le résultat.\n\nJe reste à votre disposition pour en parler.\n\nCordialement,\n\n" + SIG_LEA,
  "crit": ["Un remerciement en ouverture", "Un refus net, sans détour", "Une explication simple (intérêt de l'entreprise)", "Les risques (redressement, abus de biens sociaux)", "Une solution (remboursement à la société)", "Un ton respectueux, formule de politesse et signature"]},
 {"id": "ml8", "cat": "p1", "title": "Demander un avoir à un fournisseur",
  "ctx": "Au service comptable de la SAS Bati Sud, tu contrôles la facture n° 4471 du 2 décembre du fournisseur Matériaux Provence. Elle compte 140 sacs de ciment à 7,50 € HT, alors que le bon de commande et le bon de livraison signé n'en indiquent que 120. Écart : 20 sacs, soit 150 € HT (180 € TTC). Le reste de la facture est correct.",
  "to": "Le service comptabilité clients de Matériaux Provence (fournisseur)",
  "cons": ["Citer la facture", "Décrire l'écart en comparant les documents", "Chiffrer l'écart", "Demander un avoir", "Dire ce que tu paies en attendant", "Joindre les justificatifs"],
  "chk": [["Le numéro de facture", "4471"], ["L'écart chiffré", "150|180|20 sacs"], ["La demande d'avoir", "avoir"], ["Les documents comparés", "bon de (commande|livraison)"]],
  "o": "Facture n° 4471 : écart de quantité, demande d'avoir",
  "b": "Bonjour,\n\nEn contrôlant votre facture n° 4471 du 2 décembre, nous constatons un écart sur les sacs de ciment : la facture en compte 140 à 7,50 € HT, alors que notre bon de commande et votre bon de livraison signé en indiquent 120.\n\nL'écart porte donc sur 20 sacs, soit 150 € HT (180 € TTC). Pourriez-vous nous adresser un avoir de ce montant ? Vous trouverez en pièces jointes le bon de commande et le bon de livraison.\n\nNous réglerons le reste de la facture à l'échéance prévue.\n\nCordialement,\n\n" + SIG_TB,
  "crit": ["La référence de la facture", "L'écart décrit en comparant facture, bon de commande et bon de livraison", "L'écart chiffré (HT et TTC)", "Une demande d'avoir explicite", "Ce qui sera payé en attendant", "Les justificatifs joints, formule de politesse et signature"]},
 {"id": "ml9", "cat": "p2", "title": "Proposer un rendez-vous de bilan",
  "ctx": "Les comptes de la SARL Le Fournil du Port sont prêts. Ta cheffe de mission, Mme Ferrand, veut les présenter à M. Garcia lors d'un rendez-vous d'environ une heure, au cabinet ou en visioconférence. Elle est disponible le mardi 9 février à 10 h, le jeudi 11 février à 14 h ou le vendredi 12 février à 9 h.",
  "to": "M. Garcia, gérant de la SARL Le Fournil du Port (client du cabinet)",
  "cons": ["Annoncer que les comptes sont prêts", "Dire qui présente et combien de temps", "Proposer les trois créneaux en liste", "Laisser le choix du format", "Demander une réponse"],
  "chk": [["Les trois créneaux", "9 février[\\s\\S]*11 février[\\s\\S]*12 février"], ["La durée", "une heure|1 ?h(eure)?\\b|60 min"], ["Le choix cabinet ou visio", "visio|à distance"]],
  "o": "Présentation de vos comptes : choix d'un rendez-vous",
  "b": "Bonjour Monsieur Garcia,\n\nVos comptes annuels au 31 décembre sont prêts. Mme Ferrand, cheffe de mission, souhaite vous les présenter lors d'un rendez-vous d'environ une heure, au cabinet ou en visioconférence selon votre préférence.\n\nElle vous propose les créneaux suivants :\n- mardi 9 février à 10 h ;\n- jeudi 11 février à 14 h ;\n- vendredi 12 février à 9 h.\n\nPourriez-vous m'indiquer celui qui vous convient, ainsi que le format souhaité ? Nous vous enverrons ensuite une confirmation.\n\nCordialement,\n\n" + SIG_LEA,
  "crit": ["L'objet du rendez-vous et la durée", "Les créneaux présentés en liste, avec jour et heure", "Le choix entre cabinet et visioconférence", "Une demande de réponse claire", "Formule de politesse et signature"]},
 {"id": "ml10", "cat": "p4", "title": "Note de frais sans justificatifs",
  "ctx": "Au service comptable de la SAS Bati Sud, tu reçois la note de frais de novembre de Karim Benali, conducteur de travaux : 312 € (repas, péage, carburant). Il manque les tickets des repas (64 €) et du péage (18,40 €). Sans justificatif, ces dépenses ne peuvent être ni remboursées ni comptabilisées. Pour que le remboursement parte avec la paie du 5 janvier, il faut les tickets avant le 28 décembre. C'est un collègue : un « Bonjour Karim » convient, avec le vouvoiement.",
  "to": "Karim Benali, conducteur de travaux (collègue)",
  "cons": ["Accuser réception de la note de frais", "Lister les tickets manquants avec leurs montants", "Expliquer pourquoi ils sont nécessaires", "Donner la date limite et ce qu'elle permet", "Proposer une solution si un ticket est perdu"],
  "chk": [["Les tickets manquants", "64|18[,.]40|repas|péage"], ["La date limite du 28 décembre", "28 décembre"], ["La raison : le justificatif", "justificatif"]],
  "o": "Note de frais de novembre : 2 justificatifs manquants",
  "b": "Bonjour Karim,\n\nJ'ai bien reçu votre note de frais de novembre (312 €). Pour pouvoir vous la rembourser, il me manque deux justificatifs :\n- le ticket des repas (64 €) ;\n- le ticket du péage (18,40 €).\n\nSans justificatif, ces dépenses ne peuvent être ni remboursées ni comptabilisées. Pourriez-vous me les transmettre avant le 28 décembre ? Ainsi, le remboursement complet partira avec la paie du 5 janvier.\n\nSi un ticket est perdu, vous pouvez demander un duplicata au restaurant, ou télécharger le relevé de votre badge de télépéage.\n\nMerci d'avance,\n\n" + SIG_TB,
  "crit": ["Un accusé de réception de la note de frais", "Les tickets manquants listés avec leurs montants", "La raison (pas de remboursement sans justificatif)", "La date limite et son intérêt pour le collègue", "Une solution pour un ticket perdu", "Un ton cordial entre collègues, signature"]},
 {"id": "ml11", "cat": "p3", "title": "Expliquer la facture électronique à un client",
  "ctx": "Le cabinet prévient ses clients de la réforme de la facturation électronique entre entreprises. La SARL Le Fournil du Port vend surtout à des particuliers, mais livre aussi des restaurants. Depuis le 1er septembre 2026, toute entreprise doit pouvoir recevoir des factures électroniques. À partir du 1er septembre 2027, les PME et microentreprises devront émettre leurs factures aux entreprises sous forme électronique, via une plateforme agréée ; pour les ventes aux particuliers, pas de facture électronique, mais les montants devront être transmis à l'administration. Tu proposes un rendez-vous de 30 minutes pour choisir la plateforme.",
  "to": "M. Garcia, gérant de la SARL Le Fournil du Port (client du cabinet)",
  "cons": ["Annoncer le sujet simplement", "Distinguer recevoir (2026) et émettre (2027)", "Dire ce qui change pour ses ventes aux particuliers", "Proposer un accompagnement concret"],
  "chk": [["La réception depuis septembre 2026", "2026"], ["L'émission à partir de septembre 2027", "2027"], ["La plateforme agréée", "plateforme"], ["Une proposition d'accompagnement", "rendez-vous|accompagn|aider"]],
  "o": "Facture électronique : ce qui change pour Le Fournil du Port",
  "b": "Bonjour Monsieur Garcia,\n\nLa réforme de la facturation électronique entre entreprises se met en place, et je souhaitais vous indiquer ce qu'elle change pour vous :\n- depuis le 1er septembre 2026, votre société doit pouvoir recevoir les factures électroniques de ses fournisseurs ;\n- à partir du 1er septembre 2027, les factures que vous adressez aux restaurants devront être émises sous forme électronique, par l'intermédiaire d'une plateforme agréée.\n\nVos ventes en boutique aux particuliers ne donneront pas lieu à une facture électronique, mais leurs montants devront être transmis à l'administration par cette même plateforme.\n\nNous vous proposons un rendez-vous de 30 minutes pour choisir ensemble la plateforme la mieux adaptée et organiser le passage. Pourriez-vous me donner vos disponibilités ?\n\nCordialement,\n\n" + SIG_LEA,
  "crit": ["Le sujet annoncé sans jargon", "Les deux étapes distinguées : recevoir, puis émettre", "Les dates justes", "Ce qui change pour les ventes aux particuliers", "Une proposition d'accompagnement concrète", "Formule de politesse et signature"]},
 {"id": "ml12", "cat": "p2", "title": "Signaler un écart à sa cheffe de mission",
  "ctx": "Tu fais le rapprochement bancaire au 31 décembre de la SAS Optique Lumière. Le compte 512 affiche 19 042,30 € et le relevé 18 742,30 € : écart de 300 €. Tu as trouvé la cause : le chèque client n° 7731 de 300 €, enregistré en comptabilité le 30 décembre, n'apparaît pas sur le relevé. Soit il a été remis en banque après le 31 décembre, soit il n'a jamais été déposé. Tu informes Mme Ferrand, ta cheffe de mission, et tu proposes une démarche.",
  "to": "Mme Ferrand, cheffe de mission (ta responsable)",
  "cons": ["Dire de quel dossier et de quel travail il s'agit", "Chiffrer l'écart avec les deux soldes", "Donner la cause trouvée et les hypothèses", "Proposer une démarche", "Demander son accord"],
  "chk": [["Les deux soldes ou l'écart", "300|18[  .]?742|19[  .]?042"], ["La cause : le chèque", "chèque|7731"], ["Ta proposition", "propos|bordereau|vérifi"]],
  "o": "Optique Lumière : écart de 300 € au rapprochement bancaire du 31/12",
  "b": "Bonjour Madame Ferrand,\n\nEn faisant le rapprochement bancaire au 31 décembre de la SAS Optique Lumière, j'obtiens un écart de 300 € : le compte 512 affiche 19 042,30 € et le relevé 18 742,30 €.\n\nL'écart correspond au chèque client n° 7731 de 300 €, enregistré en comptabilité le 30 décembre mais absent du relevé. Deux explications sont possibles : il a été remis en banque après le 31 décembre, ou il n'a jamais été déposé.\n\nJe vous propose de demander à Mme Nguyen le bordereau de remise de chèques et de vérifier le relevé de janvier. Si le chèque y figure, l'écart sera simplement justifié dans l'état de rapprochement.\n\nSouhaitez-vous que je contacte la cliente ?\n\nCordialement,\n\nLéa Martin",
  "crit": ["Le dossier et le travail concernés dans l'objet", "L'écart chiffré avec les deux soldes", "La cause trouvée et les deux hypothèses", "Une démarche proposée (bordereau, relevé de janvier)", "Une question finale qui demande son accord", "Un message court et factuel"]},
]
for m in MAILS:
    assert "—" not in js(m), m["id"]

RULES = [
 ["L'objet", "Court et précis : il dit de quoi il s'agit et, si possible, ce que tu attends (« Pièces à transmettre avant le 20 janvier »). Jamais vide, jamais « Bonjour » ou « Urgent »."],
 ["La formule d'appel", "« Bonjour Monsieur Garcia, », « Madame Roux, » ; « Madame, Monsieur, » si tu ne connais pas le nom. Jamais « Salut » ni le prénom seul avec un client."],
 ["Le premier paragraphe", "Le contexte en une ou deux phrases : pourquoi tu écris."],
 ["Le cœur du message", "Une demande claire. Plusieurs éléments ? Une liste, une ligne par élément. Les références et les montants exacts (numéro de facture, date, montant)."],
 ["Le délai et la réponse", "Une date précise plutôt que « rapidement », et comment répondre ou envoyer les documents. Annonce les pièces jointes, et vérifie qu'elles sont jointes."],
 ["La formule de politesse", "« Cordialement, » ou « Bien cordialement, » suffit dans un mail. « Je vous prie d'agréer… » est réservé aux courriers formels."],
 ["La signature", "Prénom et nom, fonction, cabinet ou entreprise, et souvent le téléphone."],
 ["Le ton", "Vouvoiement, phrases courtes, aucune abréviation ni émoticône, pas de majuscules (elles donnent l'impression de crier). Reste factuel et calme, même face à un client agacé : le mail est une trace écrite."],
 ["La confidentialité", "Le secret professionnel s'applique : n'envoie les informations d'un client qu'à lui, et mets les destinataires en copie cachée (Cci) pour un envoi à plusieurs clients."],
 ["La relecture", "Orthographe, destinataires, montants, dates, pièce jointe : relis toujours avant d'envoyer."],
]
assert "—" not in js(RULES)

ENGINE = """
/* ---------- Mails pro : rédiger un mail de collaborateur comptable, vérification automatique, modèle, auto-évaluation ---------- */
const MAILS = %s;
const MAIL_RULES = %s;
const MAILBY = Object.fromEntries(MAILS.map(m => [m.id, m]));
let ML = null; // mail en cours
let mlSaveT = null;
const ML_POL = /^(bien |très )?cordialement|salutations|bien à vous|je vous prie d'agréer|veuillez agréer|merci (d'avance|par avance)|bonne (journée|fin de journée|soirée|semaine)/i;
function mlDraft(id) { S.mld = S.mld || {}; return S.mld[id] || { o: "", t: "" }; }
function mlAuto(m, o, t) {
  const lines = t.split(/\\n/).map(x => x.trim()).filter(Boolean), words = (t.match(/[\\p{L}\\d][\\p{L}\\d'’-]*/gu) || []).length;
  const first = lines[0] || "", pi = lines.findIndex(l => ML_POL.test(l)), ow = o.trim().split(/\\s+/).filter(Boolean);
  const forme = [
    ["Un objet précis (au moins 3 mots)", ow.length >= 3 && !/^(bonjour|question|urgent|info|information|mail|relance)\\.?$/i.test(o.trim())],
    ["Une formule d'appel (« Bonjour Madame… », « Madame, Monsieur, »)", /^(bonjour|bonsoir|madame|monsieur|mesdames|messieurs|cher|chère)\\b/i.test(first)],
    ["Le vouvoiement", !/(^|[^\\p{L}])(tu|toi|ton|tes|t['’](as|es|en))(?![\\p{L}])/iu.test(t)],
    ["Aucune familiarité ni abréviation (salut, stp, cdlt…)", !/(^|[^\\p{L}])(salut|coucou|hello|bisous|bjr|slt|stp|svp|cdlt|pk|pcq|asap|mdr|lol)(?![\\p{L}])/iu.test(o + " " + t)],
    ["Aucune émoticône ni « !! »", !/[\\u{1F300}-\\u{1FAFF}\\u{2600}-\\u{27BF}]|!{2,}|\\?{2,}|[:;]-?[)(DP]/u.test(o + " " + t)],
    ["Une formule de politesse (« Cordialement, »)", pi >= 0],
    ["Une signature après la formule de politesse", pi >= 0 && pi < lines.length - 1],
    [`Une longueur adaptée : ${words} mot${words > 1 ? "s" : ""} (vise 60 à 220)`, words >= 60 && words <= 220]];
  const fond = (m.chk || []).map(([lab, re]) => [lab, new RegExp(re, "iu").test(o + "\\n" + t)]);
  return { forme, fond };
}
function mlList(L) { return `<ul class="ml-chk">${L.map(([lab, ok]) => `<li class="${ok ? "ok" : "ko"}"><span class="ml-dot" aria-hidden="true">${ok ? "✓" : "✗"}</span><span>${h(lab)}<span class="sr-only">${ok ? " : présent" : " : absent"}</span></span></li>`).join("")}</ul>`; }
function mlCard(m) {
  const sc = (S.x || {})[m.id], d = (S.mld || {})[m.id];
  return `<button class="ex-card" style="${hueStyle(m.cat)}" data-act="exMail" data-mid="${m.id}"><span class="mini">${h(CAT[m.cat].code)}</span><b>${h(m.title)}</b><span class="muted">${sc ? `Dernière auto-évaluation : ${sc[2]} %%` : d && (d.t || d.o) ? "Brouillon en cours" : "À rédiger"}</span></button>`;
}
function mailHome() {
  return `<section class="stack">
      <div class="sec-head"><h2>Mails pro</h2><p>${MAILS.length} situations de collaborateur comptable, en cabinet ou en service comptable. Tu rédiges le mail, l'appli vérifie la forme et repère les éléments attendus, puis tu compares au mail modèle.</p></div>
      <details class="panel ml-rules"><summary><b>Les règles d'un mail pro</b> <span class="muted small">(touche pour les voir)</span></summary>
        <dl>${MAIL_RULES.map(([t, d]) => `<dt>${h(t)}</dt><dd>${h(d)}</dd>`).join("")}</dl>
      </details>
      <div class="ex-grid">${MAILS.filter(m => CAT[m.cat]).map(mlCard).join("")}</div>
    </section>`;
}
function vMail() {
  const m = MAILBY[ML && ML.id]; if (!m) return vExHome();
  const d = mlDraft(m.id), a = ML.auto;
  return `<section class="runner ex-runner">
    <div class="runner-top"><span class="progress-text">Mail pro</span><span class="ep">${h(CAT[m.cat].code)} · ${h(CAT[m.cat].name)}</span></div>
    <div class="qcard">
      <span class="eyebrow">${h(m.title)}</span>
      <p class="qtext">${h(m.ctx)}</p>
      <p class="ml-to"><b>Destinataire :</b> ${h(m.to)}</p>
      <div class="label">Ton mail doit</div>
      <ul class="ml-cons">${m.cons.map(c => `<li>${h(c)}</li>`).join("")}</ul>
      <label class="label" for="mlO">Objet</label>
      <input id="mlO" class="ex-text ml-obj" type="text" autocomplete="off" placeholder="Objet du mail" value="${h(d.o || "")}">
      <label class="label" for="mlT">Message</label>
      <textarea class="ex-text" id="mlT" rows="12" placeholder="Bonjour Madame…">${h(d.t || "")}</textarea>
      <p class="muted small">Ton brouillon est gardé automatiquement.</p>
      ${a ? `<div class="feedback ml-auto"><span class="verdict ${a.forme.concat(a.fond).every(x => x[1]) ? "ok" : "ko"}">Vérification automatique</span>
        <div class="label">La forme</div>${mlList(a.forme)}
        ${a.fond.length ? `<div class="label">Les éléments attendus (repérage par mots-clés : vérifie aussi toi-même)</div>${mlList(a.fond)}` : ""}</div>` : ""}
      ${ML.shown ? `<div class="feedback"><span class="verdict ok">Mail modèle</span>
        <div class="ml-mail"><p class="ml-mail-o"><b>Objet :</b> ${h(m.o)}</p><div class="ml-mail-b">${h(m.b)}</div></div>
        <p class="muted small">Ce n'est pas la seule bonne réponse : ce qui compte, c'est que ton mail remplisse les mêmes critères.</p>
        <div class="label">Coche ce que ton mail contient vraiment</div>
        <div class="ex-crit">${m.crit.map((c, k) => `<label><input type="checkbox" data-crit="${k}" ${ML.crit && ML.crit[k] ? "checked" : ""}> ${h(c)}</label>`).join("")}</div></div>` : ""}
    </div>
    <div class="row">${ML.shown ? `<button class="btn primary" data-act="mlScore">Enregistrer mon auto-évaluation</button><button class="btn" data-act="mlReset">Recommencer ce mail</button>` : `<button class="btn" data-act="mlCheck">Vérifier mon mail</button><button class="btn primary" data-act="mlShow">Voir le mail modèle</button>`}<button class="btn small" data-act="mlBack">Tous les mails</button></div>
  </section>`;
}
function mlGrab() {
  if (!ML) return; const o = document.getElementById("mlO"), t = document.getElementById("mlT"); if (!o || !t) return;
  S.mld = S.mld || {}; S.mld[ML.id] = { o: o.value, t: t.value };
}
""" % (js(MAILS), js(RULES))

# 1) icône
rep("const ICON = {\n", "const ICON = {\n  mail: SVG('<rect x=\"3\" y=\"5\" width=\"18\" height=\"14\" rx=\"2\"/><path d=\"m3.5 6.5 8.5 6.5 8.5-6.5\"/>'),\n")
# 2) données et moteur
rep("const REDACBY = Object.fromEntries(REDAC.map(r => [r.id, r]));\n",
    "const REDACBY = Object.fromEntries(REDAC.map(r => [r.id, r]));\n" + ENGINE)
# 3) onglet
rep('["redac", ICON.pen, "Rédactions", `${REDAC.length} sujets`], ',
    '["redac", ICON.pen, "Rédactions", `${REDAC.length} sujets`], ["mails", ICON.mail, "Mails pro", `${MAILS.length} situations à rédiger`], ')
# 4) contenu de l'onglet
rep('      <div class="ex-grid">${REDAC.map(redCard).join("")}</div>\n    </section>` : ""}',
    '      <div class="ex-grid">${REDAC.map(redCard).join("")}</div>\n    </section>` : ""}\n    ${EXT === "mails" ? mailHome() : ""}')
# 5) vue
rep("redac: vRedac", "redac: vRedac, mail: vMail")
# 6) actions
a = 'case "exRedac": { const r = REDACBY[b.dataset.rid]; if (r && lockedCat(r.cat)) { lockSheet(r.cat); break; } RD = { id: b.dataset.rid }; go("redac"); break; }'
rep(a, a + """
    case "exMail": { const m = MAILBY[b.dataset.mid]; if (m && lockedCat(m.cat)) { lockSheet(m.cat); break; } ML = { id: b.dataset.mid }; go("mail"); break; }
    case "mlCheck": { mlGrab(); const d = mlDraft(ML.id); if (!(d.t || "").trim()) { toast("Écris d'abord ton mail"); break; } ML.auto = mlAuto(MAILBY[ML.id], d.o || "", d.t || ""); touch(); render(); setTimeout(() => { const e = document.querySelector(".ml-auto"); if (e) e.scrollIntoView({ behavior: RM ? "auto" : "smooth", block: "start" }); }, 60); break; }
    case "mlShow": { mlGrab(); const d = mlDraft(ML.id); ML.auto = mlAuto(MAILBY[ML.id], d.o || "", d.t || ""); ML.shown = true; touch(); render(); setTimeout(() => { const e = document.querySelector(".ml-mail"); if (e) e.scrollIntoView({ behavior: RM ? "auto" : "smooth", block: "start" }); }, 60); break; }
    case "mlScore": { mlGrab(); const m = MAILBY[ML.id]; wlog("x", m.cat); const ck = [...document.querySelectorAll("[data-crit]")].map(e => e.checked); const sc = Math.round(ck.filter(Boolean).length / m.crit.length * 100); S.x = S.x || {}; const o = S.x[m.id] || [0, 0, 0]; S.x[m.id] = [o[0] + 1, Math.max(o[1], sc), sc]; S.xp += Math.round(15 * sc / 100); dayLog().e++, dayLog().x = (dayLog().x || 0) + 1; bumpStreak(); touch(); toast(`Auto-évaluation enregistrée : ${sc} %`); setExTab("mails"); go("ex"); break; }
    case "mlReset": { S.mld = S.mld || {}; delete S.mld[ML.id]; ML = { id: ML.id }; touch(); render(); break; }
    case "mlBack": { mlGrab(); touch(); setExTab("mails"); go("ex"); break; }""")
# 7) brouillon gardé pendant la frappe
rep("""  if (ms) { ms.value = matFicheQuery; ms.addEventListener("input", e => { matFicheQuery = e.target.value; document.getElementById("matFicheList").innerHTML = ficheBody(matCat, matFicheQuery); }); }
}""", """  if (ms) { ms.value = matFicheQuery; ms.addEventListener("input", e => { matFicheQuery = e.target.value; document.getElementById("matFicheList").innerHTML = ficheBody(matCat, matFicheQuery); }); }
  ["mlO", "mlT"].forEach(k => { const el = document.getElementById(k); if (el) el.addEventListener("input", () => { mlGrab(); clearTimeout(mlSaveT); mlSaveT = setTimeout(touch, 700); }); });
}""")
# 8) styles
rep(".ex-crit label { display: flex; gap: 8px; align-items: flex-start; line-height: 1.4; }",
    """.ex-crit label { display: flex; gap: 8px; align-items: flex-start; line-height: 1.4; }
.ml-obj { padding: 10px 12px; }
.ml-to { margin: 4px 0 0; }
.ml-cons { margin: 0; padding-left: 1.2em; line-height: 1.5; }
.ml-chk { list-style: none; margin: 0 0 6px; padding: 0; display: flex; flex-direction: column; gap: 6px; }
.ml-chk li { display: flex; gap: 8px; align-items: flex-start; line-height: 1.4; }
.ml-dot { flex: 0 0 auto; width: 1.3em; text-align: center; font-weight: 700; }
.ml-chk li.ok .ml-dot { color: var(--ok); }
.ml-chk li.ko .ml-dot { color: var(--bad); }
.ml-mail { border: 1px solid var(--rule-strong); border-radius: var(--radius); background: var(--paper); padding: 12px 14px; margin: 8px 0; }
.ml-mail-o { margin: 0 0 10px; padding-bottom: 8px; border-bottom: 1px solid var(--rule); }
.ml-mail-b { white-space: pre-wrap; line-height: 1.55; overflow-wrap: anywhere; }
.ml-rules dl { margin: 8px 0 0; }
.ml-rules dt { font-weight: 600; margin-top: 10px; }
.ml-rules dd { margin: 2px 0 0; line-height: 1.5; }""")

open(path, "w", encoding="utf-8").write(s)
print("ok :", len(MAILS), "mails")
