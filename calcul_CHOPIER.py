#fonction pour la moyenne des ressources avec son coefficient 
import matplotlib.pyplot as plt

coeff_UE1={
    'R101':10,
    'R102':10,
    'R103':7,
    'R104':7,
    'R105':0,
    'R106':5,
    'R107':0,
    'R108':6,
    'R109':0,
    'R110':5,
    'R111':4,
    'R112':2,
    'R113':5,
    'R114':5,
    'R115':0,
    'SAE11':20,
    'SAE12':20,
    'SAE13':0,
    'SAE14':0,
    'SAE15':0,
    'SAE16':7
}


coeff_UE2={
    'R101':4,
    'R102':0,
    'R103':2,
    'R104':8,
    'R105':6,
    'R106':0,
    'R107':0,
    'R108':0,
    'R109':0,
    'R110':5,
    'R111':5,
    'R112':2,
    'R113':9,
    'R114':9,
    'R115':3,
    'SAE11':0,
    'SAE12':0,
    'SAE13':29,
    'SAE14':0,
    'SAE15':0,
    'SAE16':7
}

coeff_UE3={
    'R101':4,
    'R102':0,
    'R103':2,
    'R104':0,
    'R105':0,
    'R106':5,
    'R107':15,
    'R108':6,
    'R109':4,
    'R110':5,
    'R111':5,
    'R112':2,
    'R113':0,
    'R114':0,
    'R115':3,
    'SAE11':0,
    'SAE12':0,
    'SAE13':0,
    'SAE14':20,
    'SAE15':20,
    'SAE16':7
}
def get_color(value):
    if value>=10:
        return 'green'
    elif value>=8:
        return 'orange'
    else:
        return 'red'


         
def dicozip():
    j=[]
    k=[]
    notes=0
    n=int(input("Donne moi le nombre de notes que vous voulez rentrer :"))
    for i in range (0,n):
        j.append(str(input("Donnez le nom de la ressource tel que 'R101' dont vous voulez rentrer la note")))
        k.append(float(input("Donnez moi la moyenne corresponde à la ressource que vous venez de rentrer")))
    notes=dict(zip(j,k))
    return notes


    

def MoyCo(moyenne):
    somme=0
    sommeCo=0
    choix=0
    moy1=0
    moy2=0
    moy3=0
    while choix!=4:
        choix=int(input("Indiquez le numéro de l'UE dont vous voulez calculer la moyenne :\n 1:Calculer l'UE1 \n 2:Calculer l'UE2 \n 3:Calculer l'UE3  \n 4:Arrêter le programme \n Votre choix :"))
        if choix==1:
            for ressource in moyenne:
                somme+=moyenne[ressource]*coeff_UE1[ressource]
                sommeCo+=coeff_UE1[ressource]
            moy1=somme/sommeCo
            print( f"Votre moyenne de l'UE1 est de {moy1}.")
        elif choix==2:
            for ressource in moyenne:
                somme+=moyenne[ressource]*coeff_UE2[ressource]
                sommeCo+=coeff_UE2[ressource]
            moy2=somme/sommeCo
            print( f"Votre moyenne de l'UE1 est de {moy2}.")
        elif choix==3:
            for ressource in moyenne:
                somme+=moyenne[ressource]*coeff_UE3[ressource]
                sommeCo+=coeff_UE3[ressource]
            moy3=somme/sommeCo
            print( f"Votre moyenne de l'UE1 est de {moy3}.")
        elif choix==4:
            return moy1,moy2,moy3
            
var1,var2,var3=MoyCo(dicozip())




colors= [get_color(val) for val in [var1,var2,var3]]
plt.bar(['UE1','UE2','UE3'],[var1,var2,var3], color=colors)
plt.ylim(0,20)

