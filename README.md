# GNSS Sentinel Lab

[English](README.en.md) · [Guide d’animation](workshop/animation.pdf) · [Fiche des participants](workshop/participants.pdf) · [Résultats de référence](tests/reference.csv) · [Licence MIT](LICENSE)

**Deux centres d’hébergement annoncent leurs places libres. Combien peut-on en retenir si une horloge a reculé entre deux bilans ?**

GNSS Sentinel Lab est un simulateur hors ligne pour les ateliers de continuité de service. Il permet de comparer deux règles de décision, d’examiner les dossiers qui font basculer le résultat et de reproduire les cas d’échec. Les données sont fictives.

![Un ancien bulletin affiche 40 places de trop. Le tri par heure affichée donne 52 places et la consultation en cours en donne 12.](.github/overview.svg)

## Essayer en une minute

1. Sur GitHub, choisir **Code → Download ZIP**, puis décompresser l’archive.
2. Ouvrir [docs/index.html](docs/index.html) dans un navigateur avec JavaScript activé. Ce fichier fonctionne seul, sans serveur ni installation.
3. Dans **Places d’hébergement**, sélectionner **Retour à l’heure exacte**. Comparer les bulletins du centre A pour les tours 17 et 18.
4. Activer **Désordre et doublon**, puis essayer **Un centre ne répond pas**. Un chiffre inconnu doit rester distinct de zéro.

Quand le projet est servi sur le Web, **Lien vers cette variante** permet de copier l’adresse du scénario. **Exporter le bilan** télécharge les résultats en JSON. Le mode fichier masque le lien de partage pour éviter de diffuser un chemin local.

## Deux exercices, 24 variantes

| Exercice | Ce que l’on compare | Variantes |
| --- | --- | --- |
| Hébergement | L’heure affichée la plus récente et les réponses au tour demandé | 6 situations × 2 ordres de réception |
| Demandes d’aide | L’heure du dépôt et l’intervalle fourni par un justificatif | 4 situations × 3 taux de couverture |

### Pourquoi le premier bilan donne-t-il 52 places ?

Au tour 17, le centre A annonce 40 places. Son horloge affiche 12 h 02. Après correction, le tour 18 affiche 12 h 01 et annonce zéro place. Le centre B en annonce 12. Trier par heure retient l’ancien chiffre de A. Retenir les deux réponses du tour 18 donne 12 places.

**Limite à reproduire** — Choisir « Déclaration du centre erronée ». Quand le centre A confirme lui-même un nombre faux, les deux calculs se trompent.

### Pourquoi compter aussi les dossiers en attente ?

L’exercice contient 1 050 présentations, dont 50 répétitions. La limite de midi sépare deux lots de travail. Un intervalle qui chevauche cette limite laisse le dossier en attente.

| Règle ou hypothèse simulée | Bien classés | Mal classés | En attente |
| --- | ---: | ---: | ---: |
| Heure affichée en avance de deux minutes | 880 | 120 | 0 |
| Aucun justificatif | 0 | 0 | 1 000 |
| 80 % de justificatifs valides | 792 | 0 | 208 |
| 100 % de justificatifs valides | 990 | 0 | 10 |
| 100 % de justificatifs avancés d’une minute | 935 | 55 | 10 |

Avec 80 % de justificatifs, 200 dossiers sont sans pièce et 8 intervalles chevauchent midi. Un bilan de zéro erreur perd son sens si aucun dossier n’a été classé.

## Animer un atelier

Prévoir 30 minutes pour l’exercice d’hébergement. Distribuer la [fiche des participants](workshop/participants.pdf) et garder le [guide avec corrigé et grille d’évaluation](workshop/animation.pdf) pour l’animation. Le bouton **Imprimer sans le corrigé** prépare une fiche pour chacune des 12 variantes d’hébergement.

## Portée et limites

Le nom GNSS renvoie aux systèmes satellitaires de positionnement et de diffusion de l’heure. L’exercice débute **après** que l’animateur a déclaré l’heure incertaine. Il ne consulte aucun récepteur, ne détecte aucune interférence et ne valide aucune heure réelle. Il ne doit servir ni à orienter des personnes ni à décider de leurs droits.

L’application génère toutes les données dans le navigateur. Elle ne demande ni position, ni compte, ni import de fichiers. Les résultats décrivent les scénarios du dépôt. Le projet est indépendant de toute institution.

## Développement

Le [code HTML, CSS et JavaScript](docs/index.html) tient dans un seul fichier. Les tests Python sont facultatifs pour les utilisateurs. Ils comparent 24 variantes sur quatre largeurs de fenêtre, vérifient les fiches imprimables et contrôlent les liens de partage. Les échecs prévus font partie du corrigé.

Voir [les instructions de test et de contribution](CONTRIBUTING.md) et [le format des résultats](tests/README.md).

## Licence

Le code et les supports de cet atelier sont distribués sous [licence MIT](LICENSE).
