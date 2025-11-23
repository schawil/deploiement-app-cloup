from flask import Flask, render_template, request
from datetime import datetime
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    # Partie Dynamique 1 : L'heure du serveur
    current_time = datetime.now().strftime("%H:%M:%S")
    
    message = "Bienvenue sur mon projet Cloud !"
    
    # Partie Dynamique 2 : Gestion du formulaire
    if request.method == 'POST':
        user_name = request.form.get('username')
        if user_name:
            message = f"Enchanté, {user_name} ! Ton déploiement fonctionne."
    
    return render_template('index.html', time=current_time, msg=message)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
