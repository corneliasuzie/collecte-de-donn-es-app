# MediData — Application de collecte et analyse de données médicales

## Description
Application web de collecte et d'analyse descriptive de données de consultations médicales.
Développée avec Python (Flask) pour le TP INF232 EC2.

## Fonctionnalités
- Saisie de données patients (âge, poids, tension, diagnostic, etc.)
- Tableau de bord avec statistiques descriptives (moyenne, min, max, écart-type)
- Graphiques interactifs (répartition diagnostics, répartition par sexe)
- Gestion des enregistrements (ajout, suppression)

## Installation locale

```bash
pip install -r requirements.txt
python app.py
```
Ouvrir : http://localhost:5000

## Déploiement sur Render.com (gratuit)

1. Créer un compte sur https://render.com
2. Créer un nouveau dépôt sur https://github.com et y uploader ces fichiers
3. Sur Render : New → Web Service → connecter le dépôt GitHub
4. Paramètres :
   - Build Command : `pip install -r requirements.txt`
   - Start Command : `gunicorn app:app`
5. Cliquer sur "Deploy" → récupérer le lien public

## Structure du projet
```
medidata/
├── app.py              # Serveur Flask (backend)
├── templates/
│   └── index.html      # Interface utilisateur
├── requirements.txt    # Dépendances Python
├── Procfile            # Configuration serveur
└── data.json           # Base de données (créée automatiquement)
```
