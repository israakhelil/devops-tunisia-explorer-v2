# Difficultés et améliorations

_Auteur : Membre B_

Cette partie présente les difficultés rencontrées pendant le développement du projet Tunisia Explorer et les améliorations possibles.

## Difficultés rencontrées

Pendant le projet, nous avons rencontré quelques problèmes :

- **Connexion à GitHub :** nous avons eu une erreur `Failed to connect to github.com:443`. Le problème venait du réseau et a été résolu en changeant de connexion Internet.
- **Pull Requests :** certaines Pull Requests ont été créées avec la branche `main` comme branche de base au lieu de `dev`. Nous avons corrigé leur destination.
- **Fusion d'une Pull Request :** une Pull Request a été fusionnée dans `main` par erreur. Nous avons corrigé la situation avec une autre Pull Request vers `dev`.
- **Travail sur un seul ordinateur :** deux membres ont utilisé le même PC. Il a donc fallu faire attention à l'identité Git utilisée pour les commits.
- **Fichiers manquants :** un push a été effectué avant que tous les fichiers nécessaires soient copiés dans le projet. Nous avons dû vérifier les fichiers et corriger cela.
- **Tests :** le nombre de tests est passé de 6 à 9 pendant l'avancement du projet.
- **Pipeline Release :** le job Release ne se lance pas automatiquement après la création d'un tag. Ce comportement reste à améliorer.

Nous n'avons pas constaté de limite de l'API GitHub ni de conflit Git confirmé. Le problème de connexion était lié au réseau.

## Améliorations possibles

Pour améliorer le projet, nous proposons :

- Ajouter davantage de tests unitaires dans le pipeline des Pull Requests.
- Automatiser la publication de l'image Docker sur Docker Hub après validation.
- Configurer les notifications et les webhooks GitHub pour mieux suivre les événements du dépôt.
- Corriger le déclenchement automatique du pipeline Release lors de la création d'un tag.
- Améliorer l'organisation du travail en équipe pour éviter les erreurs de branche et les problèmes liés aux fichiers manquants.

## Conclusion

Ce projet nous a permis de mieux comprendre le fonctionnement de Git, GitHub, Docker et Jenkins.

Nous avons appris à travailler avec les branches, les Pull Requests, les pipelines CI/CD et les conteneurs Docker. Nous avons aussi compris l'importance de vérifier les commits, les branches de destination et les résultats des tests avant de fusionner une Pull Request.

Enfin, ce travail nous a permis d'améliorer notre communication et notre organisation au sein de l'équipe.

