# Application et Dockerisation

_Auteur : Membre B_

## 1. L'application Tunisia Explorer

Tunisia Explorer est une application web qui permet de consulter les gouvernorats de la Tunisie et leurs régions.

L'application contient une interface web qui affiche les 24 gouvernorats. L'utilisateur peut consulter les informations, filtrer les gouvernorats par région et effectuer une recherche.

L'API est développée avec FastAPI. Elle contient plusieurs routes :

- `/health` : vérifie si l'application fonctionne.
- `/api/gouvernorats` : retourne la liste des 24 gouvernorats.
- `/api/gouvernorats/{nom}` : retourne les informations d'un gouvernorat.
- `/api/regions` : retourne les régions et leurs statistiques.
- `/api/search` : permet de rechercher un gouvernorat.

La page web affiche également la version du build en bas de la page.

**Captures de l'application :**

![Page web - partie supérieure](img/page-web-haut.png)

![Page web - partie inférieure](img/page-web-bas.png)

## 2. Le Dockerfile multi-stage

Pour dockeriser l'application, nous avons utilisé un Dockerfile avec trois étapes :

**Étape 1 : Builder**

Cette étape installe les dépendances Python à partir du fichier `requirements.txt`. Les dépendances sont installées dans un dossier qui sera utilisé dans les étapes suivantes.

**Étape 2 : Test**

Cette étape installe les outils nécessaires aux tests, notamment `pytest` et `httpx`. Elle copie les fichiers de l'application et les tests unitaires, puis exécute les tests avec `pytest`.

**Étape 3 : Image finale**

Cette étape crée l'image finale de l'application. Elle récupère les dépendances installées dans l'étape Builder et copie le code de l'application.

Nous avons aussi utilisé plusieurs éléments :

- `PY_VERSION` : permet de choisir la version Python (3.11 ou 3.12).
- `APP_VERSION` : indique la version de l'application.
- `GIT_COMMIT` : permet d'identifier le commit utilisé.
- `USER appuser` : permet d'exécuter l'application avec un utilisateur non-root.
- `HEALTHCHECK` : vérifie automatiquement si l'application répond correctement sur `/health`.

Après le lancement du conteneur, nous avons vérifié son état avec `docker ps`. Le statut affiché était `healthy` pour les deux versions Python.

**Captures des conteneurs :**

![Conteneur Python 3.12 healthy](img/docker-healthy-python312.png)

![Conteneur Python 3.11 healthy](img/docker-healthy-python311.png)

## 3. Performance de build

Nous avons testé l'application avec deux versions de Python : 3.11 et 3.12.

Les résultats obtenus sont les suivants :

| Mesure | Python 3.12 | Python 3.11 |
|---|---:|---:|
| Premier build | 114.2 s | 44.1 s |
| Build avec cache | 4.548 s | 4.824 s |
| Taille disque (Disk Usage) | 200 MB | 210 MB |
| Taille du contenu (Content Size) | 48.5 MB | 50.9 MB |
| État du conteneur | Healthy | Healthy |

Les builds suivants étaient beaucoup plus rapides grâce au cache Docker. Les résultats montrent que le cache permet de réduire considérablement le temps de construction.

**Captures des builds :**

![Premier build Python 3.12](img/docker-build-python312.png)

![Premier build Python 3.11](img/docker-build-python311.png)

![Build Python 3.12 avec cache](img/docker-build-cache.png)

**Capture des images Docker :**

![Image Docker Python 3.12](img/docker-images-python312.png)

## 4. Rôle du fichier .dockerignore

Le fichier `.dockerignore` permet d'exclure les fichiers qui ne sont pas nécessaires à la construction de l'image Docker.

Dans notre projet, il exclut notamment `.git`, les fichiers cache Python, les rapports, les fichiers CI, les scripts et les fichiers Markdown. Cela permet de réduire le contexte envoyé à Docker et d'éviter de copier des fichiers inutiles.

