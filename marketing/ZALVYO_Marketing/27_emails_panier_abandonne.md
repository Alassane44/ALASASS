# 27. E-mails de panier abandonné (27/12/2026)

Statut : **textes validés par Alass (27/12)**. Pas encore activés. BOFU, cliente qui connaît déjà le produit. Ton sobre, tutoiement, sans remise.

## E-mail 1 : 1 heure après
**Oggetto :** Il tuo carrello è ancora qui
**Anteprima :** Puoi riprendere l'ordine da dove l'hai lasciato.

> Ciao,
>
> hai iniziato un ordine su Zalvyo, ma non è stato completato. Abbiamo tenuto il tuo carrello: puoi riprendere da dove eri rimasta.
>
> **[ Riprendi il tuo ordine ]**
>
> Prima di decidere, ecco le cose utili da sapere:
>
> - **Pagamento:** TWINT (in Svizzera), carta, PayPal o Klarna.
> - **Un solo pagamento:** nessun abbonamento.
> - **Consegna gratuita e tracciata:** prepariamo l'ordine in 1-2 giorni lavorativi, poi la consegna stimata è di 5-8 giorni lavorativi.
>
> Qualcosa non ha funzionato durante il pagamento? Rispondi a questa e-mail: ti aiutiamo in italiano.
>
> A presto,
> Il team Zalvyo

**FR :** Objet : Ton panier est encore là. Aperçu : tu peux reprendre là où tu t'étais arrêtée. / Tu as commencé une commande, elle n'est pas terminée, nous avons gardé ton panier. [Reprends ta commande] Paiement : TWINT (en Suisse), carte, PayPal ou Klarna. Un seul paiement, pas d'abonnement. Livraison gratuite et suivie : 1-2 jours ouvrés de préparation, puis 5-8 jours ouvrés estimés. Quelque chose n'a pas marché au paiement ? Réponds à cet e-mail, on t'aide en italien.

## E-mail 2 : 24 heures après
**Oggetto :** Hai un dubbio? Hai 30 giorni per provarla
**Anteprima :** Anche se la barretta è già stata usata.

> Ciao,
>
> forse vuoi pensarci ancora un po'. È normale: quando si è già provato tanto, si vuole essere sicure.
>
> Per questo hai **30 giorni dalla consegna** per provare il rituale. Se non ti convince, ti rimborsiamo **anche se hai già usato la barretta**, e le spese di reso sono a carico nostro.
>
> Il gesto è semplice: passi la barretta sulle radici bagnate, massaggi 60 secondi e risciacqui. 2-3 volte a settimana.
>
> **[ Torna al tuo carrello ]**
>
> Il **Pack 2+2 gratis + 3 regali** è disponibile fino a domenica 3 gennaio.
>
> Hai una domanda? Rispondi a questa e-mail, leggiamo ogni messaggio.
>
> A presto,
> Il team Zalvyo

**FR :** Objet : Un doute ? Tu as 30 jours pour l'essayer. Aperçu : même si la barre a déjà été utilisée. / Tu veux peut-être encore réfléchir. C'est normal : quand on a déjà beaucoup essayé, on veut être sûre. Tu as 30 jours après la livraison. Si elle ne te convainc pas, on te rembourse même si la barre est utilisée, et on paie le retour. Le geste : barre sur racines mouillées, massage 60 secondes, rinçage, 2-3 fois par semaine. [Retourne à ton panier] Le Pack 2+2 offert + 3 cadeaux est disponible jusqu'au dimanche 3 janvier. Une question ? Réponds à cet e-mail, on lit chaque message.

## Avant d'activer
1. Vérifier qu'aucun e-mail de panier abandonné n'est déjà actif (Shopify, Omnisend, Klaviyo) : sinon la cliente en reçoit deux.
2. Relier le bouton au lien de reprise du panier de l'outil.
3. **Le 3 janvier au soir : retirer la phrase du Pack 2+2** de l'e-mail 2.
4. Kaching : garder seulement le 2+2, sinon l'e-mail contredit la page.
5. Arrêter l'e-mail 2 si la cliente a commandé.
6. Envoyer aux clientes qui ont accepté de recevoir des e-mails (règles suisses et italiennes à vérifier pour les autres).

---

## Suite (27/12/2026)

- **Klaviyo est géré par une autre personne (décision d'Alass) : Claude n'y touche pas.** Rien n'y a été modifié, lecture seule.
- Les 2 textes ci-dessus sont à transmettre à cette personne si Alass le souhaite. Ne pas les ajouter par-dessus les e-mails déjà actifs : les remplacer, ou ne pas les utiliser.
- Problème vu pendant la lecture (V) : dans le flow « paiement abandonné », l'e-mail n° 1 utilise les champs de l'événement « Added to Cart » (`event.URL`, `event.ImageURL`, `Product Name`, `VariantID`, `Quantity`), absents de l'événement « Checkout Started ». Produit et photo vides, bouton vers `zalvyo.com/cart/:` = erreur 404. Le bon lien est dans `event.extra.checkout_url`.
- Dans le flow « panier abandonné », l'e-mail n° 4 contient une image avec l'adresse provisoire `URL_DE_LA_FLECHE` (image cassée).
