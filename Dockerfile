# 1. On part d'une image de base officielle Python (version légère "slim")
FROM python:3.9-slim

# 2. On définit le dossier de travail à l'intérieur du conteneur
WORKDIR /app

# 3. On copie le fichier des dépendances vers le conteneur
COPY requirements.txt .

# 4. On installe les dépendances (Flask) à l'intérieur du conteneur
RUN pip install --no-cache-dir -r requirements.txt

# 5. On copie tout le reste du code (app.py, templates/) dans le conteneur
COPY . .

# 6. On informe Docker que l'app écoute sur le port 5000
EXPOSE 5000

# 7. La commande de démarrage : quand le conteneur se lance, il exécute ceci
CMD ["python", "app.py"]
