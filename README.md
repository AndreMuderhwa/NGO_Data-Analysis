# API REST - Endpoints CRUD

Les ressources suivantes sont disponibles :

- Organizations
- Users
- Projects
- Forms
- Submissions
- Indicators
- Reports

## Endpoints standards

Pour chaque ressource (`organizations`, `users`, `projects`, `forms`, `submissions`, `indicators`, `reports`) :

| Méthode | Endpoint | Description |
|----------|----------|-------------|
| GET | `/api/{resource}/` | Lister tous les éléments |
| POST | `/api/{resource}/` | Créer un nouvel élément |
| GET | `/api/{resource}/{id}/` | Récupérer un élément spécifique |
| PUT | `/api/{resource}/{id}/` | Modifier un élément existant |
| DELETE | `/api/{resource}/{id}/` | Supprimer un élément |

## Exemple

### Gestion des projets

| Méthode | Endpoint | Action |
|----------|----------|---------|
| GET | `/api/projects/` | Liste des projets |
| POST | `/api/projects/` | Création d'un projet |
| GET | `/api/projects/1/` | Détails du projet n°1 |
| PUT | `/api/projects/1/` | Mise à jour du projet n°1 |
| DELETE | `/api/projects/1/` | Suppression du projet n°1 |

### Gestion des formulaires

| Méthode | Endpoint | Action |
|----------|----------|---------|
| GET | `/api/forms/` | Liste des formulaires |
| POST | `/api/forms/` | Création d'un formulaire |
| GET | `/api/forms/1/` | Détails du formulaire n°1 |
| PUT | `/api/forms/1/` | Mise à jour du formulaire n°1 |
| DELETE | `/api/forms/1/` | Suppression du formulaire n°1 |

## Codes de réponse HTTP

| Code | Signification |
|--------|---------------|
| 200 | Succès |
| 201 | Ressource créée |
| 400 | Requête invalide |
| 401 | Non authentifié |
| 403 | Accès refusé |
| 404 | Ressource introuvable |
| 500 | Erreur serveur |