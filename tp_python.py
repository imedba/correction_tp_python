# Partie 1

# CI DESSOUS JE DEFINIS 2 MACROS
NOM_ENTREPRISE = "DELL"
VERSION = 1.0

# Variables partie 4



username = input("What's your name ? ")
print("==============================")
print("PARC DE SERVEURS - "+NOM_ENTREPRISE) 
print("==============================")
print("Version "+str(VERSION))
print("Bienvenue "+username+" !")

# Partie 2

niveau = int(input("Quel est votre niveau d'accès ? (1, 2 ou 3) : "))

if (niveau == 1):
    role = "stagiaire"
    print("Accès en lecture seule")
elif (niveau == 2):
    role = "technicien"
    print("Accès standard")
elif (niveau == 3):
    role = "administrateur"
    print("Accès complet")
else:
    role = "stagiaire"
    print("Niveau inconnu, accès en lecture seule")

# Partie 3
if role == "administrateur":
    essais = 0 # J'initialise une veriable essais à 0
    authentifie = False
    while essais < 3 and authentifie == False:
        mot_de_passe = input("Mot de passe : ")
        essais = essais + 1
        if (mot_de_passe == "admin2026"):
            authentifie = True # dans le cas ou le mdp est bon
        else:
            print("Mot de passe incorrect. Essais restants : "+ str(3 - essais))
    if (authentifie == True):
        print("Authentification réussie")
    else:
        print("Accès refusé")
        role = "stagiaire"


INVENTAIRE = [
    ("web1", "10.0.0.1", 80, 45),
    ("web2", "10.0.0.2", 80, 92),
    ("db1", "10.0.0.3", 5432, 78),
    ("cache1", "10.0.0.4", 6379, 30),
    ("mail1", "10.0.0.5", 25, 88),
]

for nom, ip, port, cpu in INVENTAIRE:
    print(f"{nom} - {ip} - port {port}")
print(f"Nombre de serveurs : {len(INVENTAIRE)}")

# Ici on créer une liste vide nommé noms
noms = []
for elem in INVENTAIRE: # a chaque tour de boucle elem c'est chaque tuple de la liste, a chaque tour de boucle elem c'est chaque tuple
    noms.append(elem[0])
print(noms)

NIVEAUX_ALERTE = (75, 90)
# SEUIL_CRITIQUE = NIVEAUX_ALERTE[1]
# SEUL_ALERTE = NIVEAUX_ALERTE[0]
SEUIL_ALERTE, SEUIL_CRITIQUE = NIVEAUX_ALERTE 
# Comme ca SEUIL_ALERTE = 75 et SEUIL_CRITIQUE = 90

# print(f"SEUIL_ALERTE : {SEUIL_ALERTE} SEUIL CRITIQUE : {SEUIL_CRITIQUE}")
compteur = 0
for nom, ip, port, cpu in INVENTAIRE:
    if cpu > SEUIL_ALERTE:
        compteur = compteur + 1
print(f"Serveur au dessus du seuil d'alerte : {compteur}")

# Partie 5

SERVICES = {
    80 : "HTTP",
    443 : "HTTPS",
    22 : "SSH",
    25 : "SMTP",
    5432 : "POSTGRESQL",
    6379 : "REDIS"
}

# Afficher l'inventaire
for port in SERVICES:
    print(f"{port} : {SERVICES[port]}")

port_cherche = int(input("Quel port vous voulez ? : "))

# Ci dessous, je vérifie si le port cherché est inclus dans le dictionnaire SERVICES
if port_cherche in SERVICES:
    # Si le port existe bien dans le dictionnaire SERVICES, alors j'affiche le service
    print(f"Service : {SERVICES[port_cherche]}")
else:
    # Sinon j'affiche "Service inconnu"
    print("Service inconnu")

DROITS = {
    "stagiaire": ("1", "2", "3", "7", "d"),
    "technicien": ("1", "2", "3", "4", "5", "7", "8", "9", "t", "d"),
    "administrateur": ("1", "2", "3", "4", "5", "6", "7", "8", "9", "t", "d"),
}

# Partie 6

def afficher_banniere(titre):
    separateur = "=" * 30
    print(separateur) # Ici on affiche 30 FOIS le "="
    print(" " + titre) # On retourne à la ligne et on affiche le titre
    print(separateur) # Ici on affiche 30 FOIS le "="

def afficher_niveau_cpu(nom, cpu):
    # SEUIL_CRITIQUE = 90
    # SEUIL_ALERTE = 75
    if cpu >= SEUIL_CRITIQUE:
        print(f"🔴 {nom} : {cpu} % - CRITIQUE")
    elif cpu >= SEUIL_ALERTE:
        print(f"🟠 {nom} : {cpu} % - ALERTE")
    else:
        print(f"🟢 {nom} : {cpu} % - OK")

for nom, ip, port, cpu in INVENTAIRE:
    afficher_niveau_cpu(nom, cpu)

# Partie 6

# PascalCase
# camelCase
# snake_case
# kebab-case-bonjour-aurevoir


class Serveur:
    def __init__(self, nom, ip, port, cpu, actif = True):
        self.nom = nom
        self.cpu = cpu
        self.ip = ip
        self.port = port
        self.actif = actif

    def demarrer(self):
        self.actif = True
        print("🟢 ", self.nom, " démarré")

    def arreter(self):
        self.actif = False
        print("🔴 ", self.nom, " arreté")

    def afficher(self):
        if self.port in SERVICES:
            service = SERVICES[self.port]
        else:
            service = "inconnu"
        if self.actif == True:
            etat = "actif"
        else:
            etat = "arrêté"
        print(f"{self.nom} - {self.ip} - {self.port} ({service} - {cpu} % - {etat})")

    def verifier(self):
        if self.actif:
            afficher_niveau_cpu(self.nom, self.cpu)
        else:
            print(f"⚫ {self.nom} : arrêté")

serveur1 = Serveur("web1", "10.0.0.1", 80, 92)
serveur1.afficher()
serveur1.verifier()
serveur2 = Serveur("web2", "10.0.0.2", 80, 76)
serveur2.arreter()

class Parc:
    def __init__(self):
        self.serveurs = []

    def ajouter(self, serveur):
        self.serveurs.append(serveur)
    def afficher(self):
        for serveur in self.serveurs:
            serveur.afficher()
        print(f"Total : {len(self.serveurs)}") # len retourne la taille d'une liste, ici ca va retourner la taille de la liste serveurs
    def verifier_tout(self):
        for serveur in self.serveurs:
            serveur.verifier()
    def statistiques(self):
        nb_serveurs_actifs = 0
        nb_serveur_arrete = 0
        moyenne_cpu = 0
        cpu_max = 0
        total = 0
        cpu_max_nom = ""
        for serveur in self.serveurs:
            if serveur.actif == True:
                nb_serveurs_actifs += 1
                total += serveur.cpu
                if serveur.cpu > cpu_max:
                    cpu_max = serveur.cpu
                    cpu_max_nom = serveur.nom
            else:
                nb_serveur_arrete += 1
        print(f"Serveurs actifs : {nb_serveurs_actifs}")
        print(f"Serveurs arrêtés : {nb_serveur_arrete}")
        if nb_serveurs_actifs > 0:
            print(f"CPU moyen (actifs) : {round(total / nb_serveurs_actifs, 1)} %")
            print(f"Serveur le plus chargé : {cpu_max_nom}")
        else:
            print("Aucuns serveur actif")

    def demarrer_serveur(self, nom):
            trouve = False
            for serveur in self.serveurs:
                if serveur.nom == nom:
                    serveur.demarrer()
                    trouve = True
            if trouve == False:
                print("Serveur introuvable")
    
    def arreter_serveur(self, nom):
            trouve = False
            for serveur in self.serveurs:
                if serveur.nom == nom:
                    serveur.arreter()
                    trouve = True
            if trouve == False:
                print("Serveur introuvable")

parc1 = Parc()

for nom, ip, port, cpu in INVENTAIRE:
    parc1.ajouter(Serveur(nom, ip, port, cpu))

parc1.afficher()
parc1.statistiques()
