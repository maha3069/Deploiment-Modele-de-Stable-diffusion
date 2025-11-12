# Déploiement d’un modèle Stable Diffusion avec FastAPI & Dramatiq (Redis)

Ce projet présente une architecture complète pour déployer un modèle **Stable Diffusion** à travers une API **FastAPI**, avec gestion asynchrone des tâches lourdes via **Dramatiq** et **Redis**.

La vidéo explicative associée :  
🎥 [Devenez Maître du Déploiement IA : Stable Diffusion, Background Tasks & Scalabilité (Redis)](https://youtu.be/TjmAmbQILGU)

---

## 🧠 Objectif

Permettre le déploiement efficace d’un modèle de génération d’images Stable Diffusion, avec séparation claire entre :
- L’**API** qui reçoit les requêtes,
- Le **système de tâches en arrière-plan** (workers Dramatiq),
- Et le **broker Redis** assurant la communication entre les deux.

---

## 🚀 Fonctionnalités

- API REST basée sur **FastAPI**
- Traitement des tâches en arrière-plan avec **Dramatiq + Redis**
- Intégration du modèle **Stable Diffusion (diffusers)**
- Architecture évolutive et scalable
- Compatible CPU / GPU

---

## ⚙️ Prérequis

- Python 3.9 ou supérieur  
- Accès à un serveur Redis (local ou distant)  
- GPU (optionnel mais recommandé pour de meilleures performances)

---

## 🧩 Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/maha3069/Deploiment-Modele-de-Stable-diffusion.git
cd Deploiment-Modele-de-Stable-diffusion
```
### 2. Créer un environnement virtuel (recommandé)
```bash
python3 -m venv venv
source venv/bin/activate   # sous Linux/macOS
# ou
venv\Scripts\activate      # sous Windows
```

### 3. Installer les dépendances

```bash
pip install --upgrade pip
pip install accelerate diffusers
pip install "dramatiq[redis]"
pip install fastapi uvicorn

```

## ▶️ Lancement du projet

```bash

docker run -d --name worker-redis -p 6379:6379 redis     //lancer le serveur redis 
dramatiq -p 1 -t 1 with_worker.worker         //lancer le worker 
uvicorn with_worker.api:app --reload      // lancer l'application

```

Allez sur http://localhost:8000/docs
et tester l'api avec 

```bash
prompt:"A cat sitting inside water",
negative_prompt:"low quality, ugly"

```




