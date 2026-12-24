# Contribuer à GNSS Sentinel Lab

## Reproduire un cas

Ouvrir `docs/index.html` dans un navigateur. Décrire le scénario, la variante, le résultat attendu et le calcul qui permet de le vérifier. Utiliser uniquement des exemples synthétiques. Ne joindre aucun journal réel, identifiant, adresse de site ou donnée personnelle.

## Exécuter les vérifications

Les commandes ci-dessous partent de la racine du dépôt. Les tests utilisent Python 3.12 et Playwright. L’installation initiale de Chromium nécessite un accès Internet. Les scénarios s’exécutent ensuite hors ligne.

### macOS et Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python -m playwright install chromium
GNSS_EXERCISE_REPORT=actual.csv .venv/bin/python tests/test_exercices.py
diff -u tests/reference.csv actual.csv
.venv/bin/python tests/test_pages.py
```

Si le navigateur a besoin de bibliothèques système sur Linux, la commande d’installation de la CI utilise `python -m playwright install --with-deps chromium`.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tests/requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
$env:GNSS_EXERCISE_REPORT = 'actual.csv'
.\.venv\Scripts\python.exe tests\test_exercices.py
Compare-Object (Get-Content tests\reference.csv) (Get-Content actual.csv) -SyncWindow 0
.\.venv\Scripts\python.exe tests\test_pages.py
```

Un rapport existant reste protégé contre l’écrasement. Pour rejouer les tests, choisir un nom de sortie libre et adapter la comparaison, ou omettre la variable `GNSS_EXERCISE_REPORT` pour faire uniquement les assertions. La variable facultative `CHROMIUM_BIN` accepte le chemin d’un exécutable Chromium déjà installé.

## Modifier l’application

Les fonctions JavaScript dans `docs/index.html` génèrent les données, appliquent les deux règles et comparent les résultats au corrigé. Garder la génération et le corrigé indépendants de la décision. Préserver l’ouverture directe du fichier, les liens de scénario et l’impression sans corrigé.

Pour une nouvelle variante, décrire les hypothèses, donner au moins un contre-exemple et adapter les tests. Expliquer tout changement apporté au [CSV de référence](tests/reference.csv). Les chiffres d’un test doivent être vérifiables indépendamment du code testé.

## Vérifier la démo avant publication

Pour simuler un hébergement classique, lancer la commande suivante depuis la racine du dépôt, puis ouvrir [la démo locale](http://127.0.0.1:8000/). Arrêter le serveur avec Ctrl+C.

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Le dossier `docs` peut être servi tel quel. Pour GitHub Pages, sélectionner **Settings → Pages → Deploy from a branch → main → /docs**, puis enregistrer. Se reporter à la [documentation GitHub Pages](https://docs.github.com/fr/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Le workflow de tests ne publie rien.

## Proposer une modification

Décrire l’effet observable, les essais effectués et les limites restantes dans la demande de fusion. Les contributions au dépôt suivent la [licence MIT](LICENSE).
