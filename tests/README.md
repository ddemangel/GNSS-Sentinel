# Interpréter les résultats

[reference.csv](reference.csv) contient 24 variantes sur quatre largeurs de fenêtre Chromium (1 320, 850, 390 et 320 pixels). Les lignes se répètent par largeur pour rendre tout écart visible. Il s’agit d’un seul moteur de navigateur.

| Exercice | Codes de situation | Variantes |
| --- | --- | --- |
| hebergement | jump = correction d’heure, shift = décalage constant, stable = témoin, absent = réponse manquante, conflict = contradiction, lie = contenu erroné | plain = ordre initial, repeat = ordre inverse et répétition de B |
| aide | shared = erreur commune, missing = heure absente, faulty = pièces erronées, normal = témoin | 0, 80 ou 100 % de dossiers avec justificatif |

Les colonnes sans objet sont vides. Un bilan d’hébergement incomplet prend la valeur `incomplet` dans le CSV et `null` pour le champ `bilan_du_tour.total` dans l’export JSON. Les trois colonnes de dossiers correspondent au tri après examen des justificatifs.

**OK signifie que le test a reproduit la valeur attendue.** Par exemple les 55 erreurs du cas `faulty` à 100 % font réussir le test lorsque le calcul retrouve bien 55 erreurs.

## Vérification indépendante

- [test_exercices.py](test_exercices.py) ouvre le fichier local, lance les téléchargements JSON et compare les résultats à un calcul distinct. Pour chaque pièce, le test énumère les onze secondes entières de l’intervalle inclusif et vérifie si elles donnent le même lot.
- [test_pages.py](test_pages.py) simule une adresse Web sous un sous-dossier sans contacter de serveur distant. Il ouvre les 24 liens, vérifie le comportement sur cinq liens invalides et contrôle la restauration d’un scénario après rechargement.

## Rejouer une variante sur le Web

Ajouter le fragment à l’URL de la démo ou copier le lien en bas de page. Les paramètres du fragment sont limités aux valeurs du tableau.

| Fragment | Résultat dans l’exercice |
| --- | --- |
| `#hebergement/jump/repeat` | 52 places selon l’heure affichée, 12 selon le tour demandé |
| `#hebergement/absent/plain` | Total inconnu |
| `#aide/shared/80` | 792 dossiers bien classés et 208 à examiner |
| `#aide/faulty/100` | 935 bien classés, 55 erreurs et 10 à examiner |

Voir les [commandes de vérification](../CONTRIBUTING.md).
