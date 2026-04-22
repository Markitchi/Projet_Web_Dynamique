# ProjetUniD — Plateforme de Gestion des Projets Académiques

**Université de Douala** — Application web dynamique pour la soumission de projets par les enseignants et les candidatures des étudiants.

## 🎨 Design

Interface inspirée du mouvement **Bauhaus** : grilles géométriques, couleurs primaires (Rouge, Bleu, Jaune), typographie sans-serif, et micro-animations.

## 🛠 Stack Technique

- **Backend** : Flask 3.1 + Flask-SQLAlchemy + Flask-Login + Flask-WTF
- **Base de données** : SQLite (développement)
- **Frontend** : Bootstrap 5 + CSS Bauhaus personnalisé
- **Tests** : pytest

## 📦 Installation

### 1. Cloner le projet

```bash
cd Projet_web_dynamique
```

### 2. Créer l'environnement virtuel

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Initialiser la base de données et les données de test

```bash
python seed.py
```

### 5. Lancer l'application

```bash
python wsgi.py
```

L'application sera accessible à l'adresse : **http://localhost:5000**

## 🔑 Identifiants de Test

| Rôle      | Email                | Mot de passe |
|-----------|----------------------|--------------|
| Enseignant | `teacher@univ.fr`   | `teacher123` |
| Étudiant   | `student@univ.fr`   | `student123` |
| Admin      | `admin@univ.fr`     | `admin123`   |

### Autres comptes de test

- **Enseignant 2** : `prof.martin@univ.fr` / `teacher123`
- **Étudiant 2** : `alice.ngo@univ.fr` / `student123`
- **Étudiant 3** : `bruno.fotso@univ.fr` / `student123`

## 🧪 Tests

```bash
# Exécuter tous les tests
python -m pytest tests/ -v

# Tests unitaires (modèles)
python -m pytest tests/test_models.py -v

# Tests d'intégration (routes)
python -m pytest tests/test_routes.py -v
```

## 📂 Structure du Projet

```
Projet_web_dynamique/
├── app/
│   ├── __init__.py          # Factory pattern (create_app)
│   ├── extensions.py        # SQLAlchemy, LoginManager, CSRF
│   ├── models.py            # User, Project, Application
│   ├── forms.py             # Validation WTForms
│   ├── translations.py      # Système bilingue FR/EN
│   ├── auth/                # Blueprint authentification
│   ├── main/                # Blueprint pages principales
│   ├── projects/            # Blueprint gestion de projets
│   ├── applications/        # Blueprint candidatures
│   ├── templates/           # Templates Jinja2
│   └── static/              # CSS Bauhaus + JavaScript
├── tests/                   # Tests unitaires & intégration
├── config.py                # Configuration Dev/Test/Prod
├── wsgi.py                  # Point d'entrée
├── seed.py                  # Données de test
├── requirements.txt         # Dépendances Python
└── README.md
```

## 🌐 Fonctionnalités

### Authentification
- Inscription avec validation email/mot de passe
- Connexion par session (Flask-Login)
- Rôles : étudiant, enseignant, admin
- Middleware de restriction par rôle

### Gestion de Projets (Enseignants)
- Créer, modifier, supprimer des projets
- Clôturer les candidatures
- Voir et gérer les candidats

### Candidatures (Étudiants)
- Rechercher et filtrer les projets ouverts
- Soumettre une lettre de motivation
- Suivre le statut des candidatures

### Tableau de Bord
- Statistiques personnalisées par rôle
- Actions rapides
- Candidatures récentes

### Internationalisation
- Support **Français** et **Anglais**
- Toggle de langue dans la barre de navigation

## 🔒 Sécurité

- Hashage des mots de passe (Werkzeug)
- Tokens CSRF sur tous les formulaires (Flask-WTF)
- Validation serveur de toutes les données
- Accès restreint par rôle via décorateurs
- ORM exclusivement (pas de SQL direct)
