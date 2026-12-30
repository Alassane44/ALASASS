# 24 · Diagnostic des paiements abandonnés (CH + IT) au 30/12/2026

Source : Shopify, en lecture seule (rapports sessions et ventes, 60 checkouts abandonnés du 21 au 30/12, commandes depuis le 10/12). Rien n'a été modifié.

## 1. Où se perdent les clientes (VÉRIFIÉ)

| Semaine | Visites | Ajout panier | Arrivées au checkout | Payées | Checkout → payé |
|---|---|---|---|---|---|
| 16/11 | 429 | 41 (9,6 %) | 34 | 19 | 56 % |
| 23/11 | 1 581 | 154 (9,7 %) | 113 | 57 | 50 % |
| 30/11 | 745 | 58 (7,8 %) | 40 | 20 | 50 % |
| 07/12 | 1 339 | 135 (10,1 %) | 107 | 53 | 50 % |
| 14/12 | 2 091 | 213 (10,2 %) | 173 | 64 | **37 %** |
| 21/12 | 3 070 | 291 (9,5 %) | 239 | 54 | **23 %** |
| 28-30/12 | 736 | 59 (8,0 %) | 50 | 8 | **16 %** |

- Le taux d'ajout au panier ne bouge pas (≈ 10 %) : les pubs Meta et la page produit amènent des gens intéressés.
- Le passage panier → checkout ne bouge pas (≈ 80 %).
- **La chute est à l'intérieur du checkout** : 1 sur 2 payait jusqu'au 13/12, puis 1 sur 3, puis 1 sur 4 à 1 sur 6.
- Mobile, 27 derniers jours contre les 27 d'avant : Suisse 37 % contre 57 %, Italie 31 % contre 50 %. Les deux pays chutent en même temps, donc la cause est commune (offre ou checkout), pas un pays.
- 45 checkouts abandonnés sur 60 (75 %) ont l'adresse remplie : les clientes vont jusqu'au dernier écran (total et paiement), puis partent.

## 2. Ce qui n'est PAS la cause (VÉRIFIÉ)

- Livraison : une seule méthode, gratuite, CH et IT (« Spedizione gratuita, assicurata e tracciata »).
- Taxes et douane : 0 ajouté au checkout.
- Paiement : Apple Pay, Shop Pay, cartes, et beaucoup de commandes CH payées sans carte (TWINT probable, À VÉRIFIER dans Shopify Payments). Échecs de paiement rares (2 sur 40 commandes).
- Le prix : il a baissé et la conversion a continué de baisser.

## 3. Causes probables

1. **L'offre change sans arrêt (VÉRIFIÉ dans les paniers)**. Du 21 au 28/12 le pack contenait 4 barres (≈ 56,5 CHF) ; le 29-30/12, 3 barres + balsamo (+ brosse) au même prix ; un panier montre 2 barres pour 31,92 CHF, alors qu'une barre seule coûte 31 CHF. Les pubs actives annoncent « 2+2 gratis + 3 regali ». Si la cliente voit au checkout autre chose que ce que la pub promet, elle part (HYPOTHÈSE À TESTER, très probable). Chaque changement remet aussi Meta en apprentissage.
2. **Cadeaux facturés quand on prend plus d'un pack (VÉRIFIÉ)**. IT 29/12 : 6 barres, Balsamo facturé 19,99 €, ligne « Spedizione Gratuita » facturée 4,99 €. CH 30/12 : Balsamo 20,61 € et E-book 9,76 € facturés. « Gratuit » écrit puis facturé = méfiance immédiate.
3. **Le checkout ressemble à une appli de dropshipping (HYPOTHÈSE)** : une fausse ligne produit « Spedizione Gratuita » / « Kostenloser Versand », un e-book à 9,76 € barré, des prix unitaires bizarres (33,62 · 33,64 · 37,93). Notre cliente est méfiante : c'est exactement ce qu'elle craint.
4. **Les fêtes (HYPOTHÈSE)** : 21-30/12, peur que le colis arrive après Noël, budgets épuisés. Cela aggrave, mais n'explique pas la chute qui commence le 14/12.
5. Bruit mineur : du trafic robot (USA ordinateur, France : 56 checkouts, 0 payé) gonfle le nombre d'abandons, sans toucher les vraies ventes.

## 4. Plan proposé (rien n'est appliqué sans l'accord d'Alass)

1. Faire soi-même 3 commandes test sur téléphone (1 barre, pack 1+1, pack 2+2) jusqu'au dernier écran, et envoyer les captures.
2. Choisir **une seule offre** et la figer 7 jours : pub = page = panier = checkout, au centime près.
3. Réparer l'appli de bundle : cadeaux à 0 quelle que soit la quantité ; supprimer la ligne produit « Spedizione Gratuita » (la méthode de livraison dit déjà « gratuita »).
4. Vérifier dans Shopify Payments que TWINT et PostFinance sont actifs pour la Suisse.
5. Vérifier que l'e-mail de panier abandonné part (Shopify ou Klaviyo / Omnisend).
6. Meta : ne pas toucher au ciblage tant que le checkout n'est pas réparé ; mettre à jour le texte des pubs si l'offre change.
7. Mesure de réussite : retrouver au moins 45-50 % entre « arrivée au checkout » et « payé ».

## 5. Tests d'Alass du 30/12 (captures + Shopify)

- **Shopify Payments est en mode test (VÉRIFIÉ)** : `livemode: false`, page « Satispay test payment », vraie Mastercard refusée « Your request used a real card while testing », commandes #1640 et #1641 marquées test. Tant que le mode test est actif, toute vraie carte est refusée (message « Les informations de votre paiement n'ont pas pu être vérifiées ») et aucun paiement n'est encaissé.
- Le mode test n'explique pas les 2 semaines : la dernière vraie commande payée est la #1639 (30/12, 08:00 heure de Paris), et toutes les commandes du 1ᵉʳ au 30/12 avant elle sont réelles (VÉRIFIÉ). Le mode test a été activé le 30/12 entre 08:00 et 10:26.
- #1641 (10:30, adresse en Suisse, 2 barres, 31,92 CHF) : commande test, donc 0 encaissé. Si ce n'est pas Alass, c'est une vraie cliente : ne pas l'expédier comme payée, la recontacter.
- Moyens de paiement Italie visibles : carte, Apple Pay, Satispay, Klarna (VÉRIFIÉ). TWINT pour la Suisse : actif (VÉRIFIÉ par Alass, 30/12). Mode test désactivé par Alass le 30/12 (aucune nouvelle commande depuis pour le confirmer dans Shopify).
- Offre actuelle dans le panier (VÉRIFIÉ) : 1 barre 32,90 € / 31 CHF ; 2 barres + e-book 33,90 € / 31,92 CHF. La 2ᵉ barre coûte 1 €. À comparer au coût de revient : c'est probablement là que la rentabilité disparaît.

## 6. Parcours vu par une cliente suisse (téléphone simulé, 30/12, sans paiement)

Captures : `diagnostic_checkout/page_produit_packs_CH.png` et `diagnostic_checkout/checkout_CH_3barres.png`.

Le checkout fonctionne (VÉRIFIÉ) : carte, PayPal, Klarna, TWINT, Shop Pay, Google Pay ; livraison gratuite ; total identique à la page (3 barres = CHF 56.48). Aucune surprise de prix.

Incohérences entre la pub, la page et le checkout (VÉRIFIÉ) :
1. Bannière et pubs « Pack 2+2 gratis + 3 regali » (4 barres), mais la page ne propose que 1, 2 ou 3 barres. Le pack 2 barres porte le badge « 1 ACQUISTATO = 2° A -50% ».
2. Prix barrés différents : CHF 138.00 sur la page, CHF 127.00 au checkout.
3. Économies affichées en euros sur une page en francs (« Risparmi 49,90€ », « 82,75€ »).
4. Étiquettes de prix inversées : « Prezzo di listino CHF 31.00 », « Prezzo scontato CHF 46.00 ».
5. Fausse urgence sur la page : « Scorte in esaurimento 93% venduto », « Produzione artigianale limitata », « Sconti del Black Month » en fin décembre, compte à rebours.
6. Dans le checkout : « Eccellente 4,8/5 su 301 recensioni verificate » (avis recyclés des clones, fichier 14 §6) et « Spedizione in 24-48h » (INCONNU : à vérifier, la promesse doit être vraie).

Conclusion : le checkout n'est pas cassé techniquement. La cliente arrive avec la promesse « 2+2 gratis », trouve autre chose, voit des chiffres qui ne collent pas (CHF/€, 138/127) et des signaux de fausse urgence. Notre avatar est méfiant : c'est le scénario qui la fait partir au moment de payer (HYPOTHÈSE À TESTER, cohérente avec la chute dès le 14/12, date du passage à l'offre 2+2).

Corrections proposées (page produit : seulement avec l'accord explicite d'Alass) : une seule offre alignée partout ; supprimer badge -50 %, € sur page CHF et étiquettes inversées ; retirer la fausse urgence et les 301 avis ; vérifier le délai 24-48h ; calculer la marge par pack.

## 7. Deux offres Kaching affichées en même temps (30/12)

- Offre réelle d'Alass : 1 barre CHF 31.00 · « Pack Essenziale » 1+1 + e-book CHF 31.92 · « Programma Intensivo di 4 Mesi » 2+2 + balsamo + e-book CHF 49.81.
- Ancienne offre (désactivée selon Alass) encore servie à une partie des visiteurs : 1 / 2 / 3 barre(s), badge « 2° A -50% », 2 barres CHF 42.36, 3 barres CHF 56.48. Les commandes réelles du 21 au 30/12 montrent les deux grilles de prix (VÉRIFIÉ).
- Le thème n'appelle Kaching que par l'app embed : le choix du pack se fait dans l'appli Kaching (offres actives, test A/B, ciblage). Pas modifiable via l'API Admin ni le thème : à faire par Alass dans Kaching (VÉRIFIÉ).
- **Le pack « 2+2 » met 3 barres dans le panier, pas 4 (VÉRIFIÉ)** : commande #1637 (CHF 49.83 = 3 barres + balsamo + e-book) et checkouts du 29-30/12. La cliente qui veut « 2 + 2 in regalo » voit 3 au checkout.
- Code promo « 100 » : 100 % de réduction sur 8 produits, sans limite ni date de fin, utilisé 12 fois (VÉRIFIÉ). À vérifier par Alass.
