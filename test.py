# class Serveur:
#     # Dans la classe
#     def __init__(self, nom, ip, port, cpu, actif = True):
#         self.nom = nom
#         self.cpu = cpu
#         self.ip = ip
#         self.port = port
#         self.actif = actif

#     def demarrer(self):
#         self.actif = True
#         print("🟢 ", self.nom, " démarré")

#     def arreter(self):
#         self.actif = False
#         print("🔴 ", self.nom, " arreté")


# # En dehors de la classe
# serveur1 = Serveur("web1", "10.0.0.1", 80, 92)

# serveur1.demarrer()


prenom = "suzanne"

if prenom == "suzanne":
    print("la variable prenom existe")
else:
    print("elle n'existe pas")


actif = True
if actif:
    print("activé")
else:
    print("desactivé")