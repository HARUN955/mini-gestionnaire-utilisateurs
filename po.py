# Mini-gestionnaire d'utilisateurs (N ° 1 Console)


# On crée une liste vide pour stocker les utilisateurs
# Chaque utilisateur sera un dictionnaire (nom, email, mot de passe)
utilisateurs = []

# Fonction pour cacher le mot de passe en l'inversant
def hash_mdp(mdp):
    return mdp[::-1]  # [::-1] veut dire inverse la chaîne

# Fonction pour ajouter un utilisateur
def ajouter_utilisateur():
    nom = input("Nom : ")
    email = input("Email : ")

    # Vérification : l'email doit contenir un @
    if "@" not in email:
        print("Email invalide ❌")
        return

    # Vérification : on ne veut pas deux fois le même email
    for u in utilisateurs:
        if u["email"] == email:
            print("Cet email existe déjà ⚠")
            return

    mdp = input("Mot de passe : ")
    if mdp == "":
        print("Mot de passe vide ❌")
        return

    # On crée un dictionnaire avec les infos de l'utilisateur
    utilisateur = {"nom": nom, "email": email, "mdp": hash_mdp(mdp)}

    # On ajoute ce dictionnaire dans la liste "utilisateurs"
    utilisateurs.append(utilisateur)

    print(f"Utilisateur {nom} ajouté ✅")

# Fonction pour afficher tous les utilisateurs
def afficher_utilisateurs():
    if not utilisateurs:
        print("Aucun utilisateur enregistré ⚠")
    else:
        print("\n--- Liste des utilisateurs ---")
        for u in utilisateurs:
            print(f"Nom: {u['nom']}, Email: {u['email']}, MDP haché: {u['mdp']}")

# Fonction pour modifier un utilisateur
def modifier_utilisateur():
    email = input("Entrez l'email de l'utilisateur à modifier : ")
    for u in utilisateurs:
        if u["email"] == email:
            print("Utilisateur trouvé ✅")
            choix = input("(nom/email/mdp) : ")  # on choisit quoi modifier

            if choix == "nom":
                u["nom"] = input("Nouveau nom : ")

            elif choix == "email":
                new_email = input("Nouvel email : ")
                if "@" not in new_email:
                    print("Email invalide ❌")
                    return
                # Vérification doublon
                for autre in utilisateurs:
                    if autre["email"] == new_email and autre is not u:
                        print("Cet email est déjà utilisé ⚠")
                        return
                u["email"] = new_email

            elif choix == "mdp":
                mdp = input("Nouveau mot de passe : ")
                if mdp == "":
                    print("Mot de passe vide ❌")
                    return
                u["mdp"] = hash_mdp(mdp)

            print("Modification effectuée ✅")
            return
    print("Utilisateur non trouvé ⚠")

# Fonction pour supprimer un utilisateur
def supprimer_utilisateur():
    email = input("Entrez l'email de l'utilisateur à supprimer : ")
    for u in utilisateurs:
        if u["email"] == email:
            utilisateurs.remove(u)  # on enlève l'utilisateur de la liste
            print("Utilisateur supprimé 🗑")
            return
    print("Utilisateur non trouvé ⚠")

# Fonction pour simuler une connexion
def connexion():
    email = input("Email : ")
    mdp = input("Mot de passe : ")
    mdp_hache = hash_mdp(mdp)  # on inverse le mot de passe

    # On vérifie si email + mot de passe correspondent à un utilisateur
    for u in utilisateurs:
        if u["email"] == email and u["mdp"] == mdp_hache:
            print(f"Connexion réussie, bonjour {u['nom']} 🔓")
            return
    print("Email ou mot de passe incorrect ❌")

# Fonction pour afficher le menu
def afficher_menu():
    print("\n=== MENU ===")
    print("1 - Ajouter un utilisateur")
    print("2 - Liste des utilisateurs")
    print("3 - Modifier un utilisateur")
    print("4 - Supprimer un utilisateur")
    print("5 - Connexion")
    print("6 - Quitter")

# Boucle principale : le programme tourne tant qu'on ne choisit pas Quitter
while True:
    afficher_menu()  # on montre le menu
    choix = input("Votre choix : ")  # on attend la réponse

    # Selon le choix, on appelle la bonne fonction
    if choix == "1":
        ajouter_utilisateur()
    elif choix == "2":
        afficher_utilisateurs()
    elif choix == "3":
        modifier_utilisateur()
    elif choix == "4":
        supprimer_utilisateur()
    elif choix == "5":
        connexion()
    elif choix == "6":
        print("Fin du programme 👋")
        break  # on sort de la boucle et le programme s'arrête
    else:
        print("Choix invalide ❌")
