# infos workshop
titre = "Workshop Git & GitHub"
date = "10 juin 2025"
lieu = "Salle B204"
duree_heures = 8

print("=== Workshop Git & GitHub ===")
print("Date :", date)
print("Lieu :", lieu)
print("Durée :", duree_heures, "heures")

# conversion minutes
minutes = duree_heures * 60
print("Durée en minutes :", minutes)

# test durée
if duree_heures > 7:
    print("dure plus d'une journée")
else:
    print("dure moins d'une journée")


# lecture fichier
participants = []

try:
    f = open("participants.txt", "r")
    
    for ligne in f:
        ligne = ligne.strip()
        infos = ligne.split(";")

        nom = infos[0]
        niveau = infos[1]
        email = infos[2]

        p = {}
        p["nom"] = nom
        p["niveau"] = niveau
        p["email"] = email

        participants.append(p)

    f.close()

    print("nombre de participants :", len(participants))

except:
    print("erreur fichier")


# affichage simple
i = 1
for p in participants:
    print(i, p["nom"], p["niveau"], p["email"])
    i = i + 1


# compter niveaux
d = 0
i = 0
a = 0

for p in participants:
    if p["niveau"] == "debutant":
        d = d + 1
    elif p["niveau"] == "intermediaire":
        i = i + 1
    else:
        a = a + 1

print("debutant :", d)
print("intermediaire :", i)
print("avance :", a)


# verifier email
for p in participants:
    if "@" not in p["email"]:
        print("email pas bon :", p["email"])


# fonctions

def afficher(liste):
    i = 1
    for p in liste:
        print(i, p["nom"], p["email"])
        i += 1


def compter(liste):
    d = 0
    i = 0
    a = 0

    for p in liste:
        if p["niveau"] == "debutant":
            d += 1
        elif p["niveau"] == "intermediaire":
            i += 1
        else:
            a += 1

    return {"debutant": d, "intermediaire": i, "avance": a}


def chercher(liste, nom):
    for p in liste:
        if nom in p["nom"]:
            return p
    return None


def ajouter(liste, nom, niveau, email):
    for p in liste:
        if p["email"] == email:
            return False

    nouveau = {"nom": nom, "niveau": niveau, "email": email}
    liste.append(nouveau)
    return True


def compte_rendu(titre, date, lieu, liste):
    f = open("compte_rendu.txt", "w")

    f.write("COMPTE RENDU\n")
    f.write(titre + "\n")
    f.write(date + "\n")
    f.write(lieu + "\n\n")

    f.write("participants : " + str(len(liste)) + "\n")

    stats = compter(liste)

    f.write("debutant : " + str(stats["debutant"]) + "\n")
    f.write("intermediaire : " + str(stats["intermediaire"]) + "\n")
    f.write("avance : " + str(stats["avance"]) + "\n\n")

    for p in liste:
        f.write(p["nom"] + " - " + p["email"] + "\n")

    f.close()


# tests
afficher(participants)
print(compter(participants))

print(chercher(participants, "Grace"))

print(ajouter(participants, "Moi", "debutant", "moi@gi2.bj"))

compte_rendu(titre, date, lieu, participants)

print("fini")