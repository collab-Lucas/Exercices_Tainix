import os

# Chemin du dossier racine (à adapter si besoin)
dossier = r"C:\Users\Lucas\Documents\PROGRAMMATION\Exo_Tainix\challenges_Python"

challenges = [
    ("Starter", "Utilisation d'une fonction"),
    ("Starter", "Boucle foreach"),
    ("Starter", "Boucle for"),
    ("Starter", "Condition"),
    ("Starter", "Variables et concaténation"),
    ("Starter", "Variables et calculs"),
    ("Starter", "Variables et calculs #2"),
    ("Starter", "Variables et concaténation #2"),
    ("Starter", "Conditions #2"),
    ("Starter", "Boucle for #2"),
    ("Starter", "Boucle foreach #2"),
    ("Starter", "Construction de fonctions"),
    ("Starter", "POO #1 – Une classe à construire"),
    ("Starter", "POO #2 – Une classe à construire"),
    ("Starter", "POO #3 – Une classe à construire"),
    ("Débutant", "Pierre-Feuille-Ciseaux"),
    ("Débutant", "Coach de foot"),
    ("Débutant", "Team Pokemon"),
    ("Débutant", "Avengers"),
    ("Débutant", "Collectionneur de figurines"),
    ("Débutant", "Cours Forrest, Cours !"),
    ("Débutant", "Braquage du coffre #1"),
    ("Débutant", "Le Sac de l'Aventurier #1"),
    ("Débutant", "Vegeta combat ses ennemis"),
    ("Débutant", "Code César"),
    ("Débutant", "Batmobile et IA"),
    ("Débutant", "L'armée de Daenerys"),
    ("Débutant", "Team Pokemon #2"),
    ("Débutant", "L'explorateur de l'espace #1"),
    ("Débutant", "Euro 2020 en 2021"),
    ("Débutant", "Rolland-Garros"),
    ("Débutant", "Chiffrement de mots de passe #1"),
    ("Débutant", "Braquage du coffre #2"),
    ("Débutant", "Les plaques d'immatriculation #1"),
    ("Débutant", "Survie sur une île déserte #1"),
    ("Débutant", "STARSHIP #1 : Défense orbitale"),
    ("Débutant", "Les notes de musique"),
    ("Débutant", "Figures géométriques"),
    ("Débutant", "Lara Croft et le message secret"),
    ("Débutant", "Données à nettoyer"),
    ("Débutant", "Puissance des sortilèges"),
    ("Débutant", "Les dev perdus sur une île"),
    ("Débutant", "#1 : Le grand saut"),
    ("Débutant", "#2 : La douche froide"),
    ("Débutant", "#3 : L'alliance"),
    ("Débutant", "Petits monstres mignons #1"),
    ("Débutant", "L'entraînement de Peach et Mario"),
    ("Débutant", "Coupe du monde de rugby #1 La mêlée"),
    ("Débutant", "Coupe du monde de rugby #2 Compter les points"),
    ("Débutant", "Le Grinch"),
    ("Débutant", "Le Pôle Express"),
    ("Débutant", "Petits monstres mignons #4"),
    ("Débutant", "CodeMind #1 : Émotions"),
    ("Débutant", "CodeMind #2 : Relaxation"),
    ("Débutant", "Un requin pendant le triathlon"),
    ("Débutant", "Jeux Olympiques – Escrime"),
    ("Débutant", "L'échelle de Scoville"),
    ("Débutant", "Greenoïd #3 – Une autre réalité"),
    ("Débutant", "Greenoïd #2 – Une piste à suivre"),
    ("Débutant", "Greenoïd #1 – Une rencontre inattendue"),
    ("Débutant", "Orion – Défense spatiale #1"),
    ("Débutant", "Jeux Olympiques – le 100m"),
    ("Débutant", "Jeux Olympiques – Plongeon"),
    ("Débutant", "Jeux Olympiques – Le tir au pistolet"),
    ("Débutant", "Orion – Défense spatiale #2"),
    ("Débutant", "Greenoïd #5 – Quelques heures de plus"),
    ("Débutant", "Greenoïd #4 – Une faille dans le système"),
    ("Débutant", "Web And Chocolate"),
    ("Débutant", "Bienvenue à AlgoPark !"),
    ("Débutant", "Affaire BL4CKWELL – Introduction"),
    ("Débutant", "Affaire BL4CKWELL – Comte Vermillon"),
    ("Débutant", "Affaire BL4CKWELL – Docteure Synapse"),
    ("Débutant", "AlgoPark #2 : la grande Roue"),
    ("Débutant", "Bug-out Shelter #1 – Le signal"),
    ("Débutant", "Bug-out Shelter #2 – Premiers indices"),
    ("Débutant", "Bug-out Shelter #5 – Surveillance externe"),
    ("Débutant", "Bug-out Shelter #4 – Silence vital"),
    ("Débutant", "Bug-out Shelter #3 – Connexion à distance"),
    ("Débutant", "+3 Days ! Introduction"),
    ("Débutant", "+3 Days ! #2 Là où la ville accroche"),
    ("Débutant", "+3 Days ! #1 Une année en secondes"),
    ("Intermédiaire", "WALL-E #1"),
    ("Intermédiaire", "Coach de foot #2"),
    ("Intermédiaire", "Break the code #1"),
    ("Intermédiaire", "Les nombres secrets de LOST"),
    ("Intermédiaire", "Combinaisons du poker #1"),
    ("Intermédiaire", "Harry Potter et le cours de potions"),
    ("Intermédiaire", "Retour vers le futur"),
    ("Intermédiaire", "Pixels de couleurs"),
    ("Intermédiaire", "Break the code #2"),
    ("Intermédiaire", "Bulma et la Capsule Corp."),
    ("Intermédiaire", "Comment noter une classe d'étudiants ?"),
    ("Intermédiaire", "Code secret et énoncé secret !"),
    ("Intermédiaire", "Team Pokemon #3"),
    ("Intermédiaire", "L'explorateur de l'espace #3"),
    ("Intermédiaire", "L'explorateur de l'espace #2"),
    ("Intermédiaire", "Détermination de mot de passe"),
    ("Intermédiaire", "Entrainement Sangoku et Végéta"),
    ("Intermédiaire", "Le train va t-il arriver à l'heure ?"),
    ("Intermédiaire", "Survie sur une île déserte #2"),
    ("Intermédiaire", "WALL-E #4 : un peu de rangement"),
    ("Intermédiaire", "Dépouillement des bulletins de vote"),
    ("Intermédiaire", "WALL-E #5, retrouve EVE !"),
    ("Intermédiaire", "STARSHIP #2 : Attention aux météorites !"),
    ("Intermédiaire", "YOLO les Pizzaïolos"),
    ("Intermédiaire", "Le maître des clés"),
    ("Intermédiaire", "Wade Wilson part en mission !"),
    ("Intermédiaire", "#4 : Le jeu des dames"),
    ("Intermédiaire", "#7 : Le fugitif"),
    ("Intermédiaire", "#6 : La preuve"),
    ("Intermédiaire", "One Piece #1"),
    ("Intermédiaire", "Environnement #1"),
    ("Intermédiaire", "Die Hard"),
    ("Intermédiaire", "Maman j'ai raté l'avion"),
    ("Intermédiaire", "Meurtre à Synthéria"),
    ("Intermédiaire", "Petits monstres mignons #3"),
    ("Intermédiaire", "Jeux Olympiques – Tableau des médailles"),
    ("Intermédiaire", "CodeMind #3 : Coach sportif"),
    ("Intermédiaire", "CodeMind #4 : Nutrition"),
    ("Intermédiaire", "Orion – Défense spatiale #5"),
    ("Intermédiaire", "Orion – Défense spatiale #4"),
    ("Intermédiaire", "Orion – Défense spatiale #3"),
    ("Intermédiaire", "Greenoïd #7 – Un message à faire passer"),
    ("Intermédiaire", "Greenoïd #6 – Un projet à couler"),
    ("Intermédiaire", "Affaire BL4CKWELL – Mademoiselle Mirage"),
    ("Intermédiaire", "Affaire BL4CKWELL – Sénatrice Sépia"),
    ("Intermédiaire", "Données à nettoyer #2"),
    ("Intermédiaire", "Bug-out Shelter #6 – Communication trompeuse"),
    ("Intermédiaire", "Bug-out Shelter #7 – Défense silencieuse"),
    ("Avancé", "WALL-E #2"),
    ("Avancé", "Attaque des Titans"),
    ("Avancé", "WALL-E #3"),
    ("Avancé", "Lara Croft aux portes d'un tombeau…"),
    ("Avancé", "L'araignée sur sa toile"),
    ("Avancé", "#5 : La percée"),
    ("Avancé", "Petits monstres mignons #2"),
    ("Avancé", "CodeMind #5 : Procrastination"),
    ("Avancé", "CodeMind #6 : Réseaux sociaux"),
    ("Avancé", "Greenoïd #8 – Une clé pour l'avenir"),
    ("Avancé", "Affaire BL4CKWELL – Colonel Firewall"),
    ("Avancé", "Affaire BL4CKWELL – Prof Algorithme"),
    ("Avancé", "Bug-out Shelter #8 – Assaut final"),
]

def clean_name(name):
    """
    Nettoie le nom de fichier en supprimant les caractères invalides de Windows
    et en remplaçant les espaces par des tirets bas pour plus de lisibilité.
    """
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        name = name.replace(char, "")
    return name.replace(" ", "_").strip()

# Compteurs pour le bilan
created_count = 0
exists_count = 0

print("Début de la création des fichiers...\n" + "-"*40)

for niveau, challenge in challenges:
    # On crée le dossier du niveau (ex: "Starter", "Débutant") à l'intérieur du dossier racine
    chemin_dossier_niveau = os.path.join(dossier, niveau)
    os.makedirs(chemin_dossier_niveau, exist_ok=True)
    
    # On génère le nom du fichier et son chemin complet
    file_name = clean_name(challenge) + ".py"
    file_path = os.path.join(chemin_dossier_niveau, file_name)

    # Création du fichier avec l'en-tête
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"# {challenge}\n\n")
        print(f"[Créé] {niveau} -> {file_name}")
        created_count += 1
    else:
        print(f"[Existe déjà] {niveau} -> {file_name}")
        exists_count += 1

# Affichage du bilan final
print("-" * 40)
print(f"Bilan : {created_count} fichiers créés, {exists_count} fichiers déjà existants.")