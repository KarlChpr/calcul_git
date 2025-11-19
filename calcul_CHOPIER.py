import matplotlib.pyplot as plt
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk

#Définition des coefficients

coeff_UE1 = {
    'R101': 10,
    'R102': 10,
    'R103': 7,
    'R104': 7,
    'R105': 0,
    'R106': 5,
    'R107': 0,
    'R108': 6,
    'R109': 0,
    'R110': 5,
    'R111': 4,
    'R112': 2,
    'R113': 5,
    'R114': 5,
    'R115': 0,
    'SAE11': 20,
    'SAE12': 20,
    'SAE13': 0,
    'SAE14': 0,
    'SAE15': 0,
    'SAE16': 7
}

coeff_UE2 = {
    'R101': 4,
    'R102': 0,
    'R103': 2,
    'R104': 8,
    'R105': 6,
    'R106': 0,
    'R107': 0,
    'R108': 0,
    'R109': 0,
    'R110': 5,
    'R111': 5,
    'R112': 2,
    'R113': 9,
    'R114': 9,
    'R115': 3,
    'SAE11': 0,
    'SAE12': 0,
    'SAE13': 29,
    'SAE14': 0,
    'SAE15': 0,
    'SAE16': 7
}

coeff_UE3 = {
    'R101': 4,
    'R102': 0,
    'R103': 2,
    'R104': 0,
    'R105': 0,
    'R106': 5,
    'R107': 15,
    'R108': 6,
    'R109': 4,
    'R110': 5,
    'R111': 5,
    'R112': 2,
    'R113': 0,
    'R114': 0,
    'R115': 3,
    'SAE11': 0,
    'SAE12': 0,
    'SAE13': 0,
    'SAE14': 20,
    'SAE15': 20,
    'SAE16': 7
}

#Fonction pour couleur des barres
def get_color(value):
    if value >= 10:
        return 'green'
    elif value >= 8:
        return 'orange'
    else:
        return 'red'

#Création de la fenêtre
fenetre = tk.Tk()
fenetre.geometry("1280x800")
fenetre.title("Calcul des moyennes")

#Génération des champs de saisie
entries = {}
k = 0
for key in coeff_UE1:
    label = ttk.Label(fenetre, text=key)
    label.grid(column=0, row=k, padx=5, pady=2)

    saisie = tk.Entry(fenetre, font=("Arial", 12))
    saisie.grid(column=1, row=k, padx=5, pady=2)
    entries[key] = saisie

    k += 1

#Fonction pour récupérer les notes saisies
def dicozip():
    notes = {}
    for key, saisie in entries.items():
        val = saisie.get()
        try:
            notes[key] = float(val) if val != "" else 0.0
        except ValueError:
            notes[key] = 0.0
    return notes

#Fonction pour calcul des moyennes
def MoyCo():
    moyenne = dicozip()

    def calcul_moyenne(coeffs):
        somme = sum(moyenne[key] * coeffs[key] for key in coeffs)
        sommeCo = sum(coeffs.values())
        if sommeCo != 0:
            return somme / sommeCo
        else:
            return 0

    moy1 = calcul_moyenne(coeff_UE1)
    moy2 = calcul_moyenne(coeff_UE2)
    moy3 = calcul_moyenne(coeff_UE3)

    # Affichage des moyennes
    resultat_label.config(text=f"Moyenne UE1 : {moy1:.2f} | UE2 : {moy2:.2f} | UE3 : {moy3:.2f}")

    #Affichage graphique
    colors = [get_color(val) for val in [moy1, moy2, moy3]]
    plt.figure(figsize=(4, 3))
    plt.bar(['UE1', 'UE2', 'UE3'], [moy1, moy2, moy3], color=colors)
    plt.ylim(0, 20)
    plt.title("Moyenne par UE")
    plt.savefig("graphique.png")
    plt.close()

    img = Image.open("graphique.png").resize((400, 300))
    photo = ImageTk.PhotoImage(img)
    canvas.create_image(0, 0, image=photo, anchor="nw")
    canvas.image = photo  # éviter que l'image soit supprimée par le garbage collector

#Bouton pour déclencher le calcul
mon_bouton2 = ttk.Button(fenetre, text="Fin de la saisie des notes", command=MoyCo)
mon_bouton2.grid(column=0, row=k + 1, columnspan=2, pady=10)

#Zone d'affichage des résultats
resultat_label = tk.Label(fenetre, text="", font=("Arial", 14))
resultat_label.grid(column=0, row=k + 2, columnspan=2, pady=10)

#Zone pour le graphique
canvas = tk.Canvas(fenetre, width=400, height=300)
canvas.grid(column=3, row=0, rowspan=30, padx=20)

fenetre.mainloop()
