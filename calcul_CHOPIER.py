#fonction pour la moyenne des ressources avec son coefficient 
import matplotlib as plt
dico={}
n=int(input("Donne moi le nombre de notes que vous voulez rentrer :"))
for i in range (0,n+1):
    dico+= {str(input("Donnez le nom de la ressource tel que 'R101' dont vous voulez rentrer la note")):float(input("Donnez moi la moyenne corresponde à la ressource que vous venez de rentrer"))}
return dico
def MoyCo(moyenne):
    somme=0
    sommeCo=0
    choix=int(input("Indiquez le numéro de l'UE dont vous voulez calculer la moyenne :\n 1:Calculer l'UE1 \n 2:Calculer l'UE2 \n 3:Calculer l'UE3 \n Votre choix : "))
    while choix!=4:
        if choix==1:
            for ressource in moyenne:
                somme+=moyenne[ressource]*coeff_UE1[ressource]
                sommeCo+=coeff_UE1[ressource]
            moy=somme/sommeCo
            return moy
        elif choix==2:
            for ressource in moyenne:
                somme+=moyenne[ressource]*coeff_UE2[ressource]
                sommeCo+=coeff_UE2[ressource]
            moy=somme/sommeCo
            return moy
        elif choix==3:
            for ressource in moyenne:
                somme+=moyenne[ressource]*coeff_UE3[ressource]
                sommeCo+=coeff_UE3[ressource]
            moy=somme/sommeCo
            return moy
        elif choix==4:
            break
    
m={
    'R101':12.34,
    'R112':15.2
}





coeff_UE1={
    'R101':10,
    'R102':10,
    'R103':7,
    'R104':7,
    'R106':5,
    'R108':6,
    'R110':5,
    'R111':4,
    'R112':2,
    'R113':5,
    'R114':5,
    'SAE11':20,
    'SAE12':20,
    'SAE16':7
}


coeff_UE2={
    'R101':4,
    'R103':2,
    'R104':8,
    'R105':6,
    'R110':5,
    'R111':5,
    'R112':2,
    'R113':9,
    'R114':9,
    'R115':3,
    'SAE13':29,
    'SAE16':7
}

coeff_UE3={
    'R101':4,
    'R103':2,
    'R106':5,
    'R107':15,
    'R108':6,
    'R109':4,
    'R110':5,
    'R111':5,
    'R112':2,
    'R115':3,
    'SAE14':20,
    'SAE15':20,
    'SAE16':7
}

print(MoyCo(dico))


