# Assistant IA local avec Docker Compose

## Présentation

Ce projet consiste à déployer un assistant d'intelligence artificielle local à l'aide de Docker Compose, Ollama et Streamlit.

## Technologies utilisées

- Docker
- Docker Compose
- Python
- Streamlit
- Ollama
- Llama 3.2

## Prérequis

- Docker et Docker Compose installés
- 4 Go de RAM libres
- 6 Go d'espace disque disponible
- Une connexion Internet pour le téléchargement initial

## Lancement du projet

Construire et démarrer les conteneurs :

`docker compose up -d --build`

Télécharger le modèle :

`docker compose exec ollama ollama pull llama3.2:1b`

Accéder à l'application :

http://localhost:8501

## Améliorations réalisées

- Ajout d'un prompt système configurable pour répondre en français.
- Gestion des erreurs lorsque le serveur Ollama est inaccessible ou que le modèle est introuvable.

## Arrêt du projet

`docker compose down`

Le modèle reste conservé grâce au volume Docker ollama-data.