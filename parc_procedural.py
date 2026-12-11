def creer_equipement(identifiant,type_eq,etat="neuf"):
    equipement={
        "id":identifiant,
        "type":type_eq,
        "etat":etat
    }
    return equipement

def ajouter_equipement(parc,equipement):
    parc.append(equipement)

def afficher_equipement(equipement):
    print(f"{equipement['id']}|{equipement['type']}|{equipement['etat']}")

def afficher_parc(parc):
    for equipement in parc:
        afficher_equipement(equipement)

def chercher_equipement(parc,identifiant):
    for equipement in parc:
        if equipement["id"] == identifiant:
            return equipement
    return None

def changer_etat(parc,identifiant,nouvel_etat):
    equipement = chercher_equipement(parc,identifiant)
    if equipement is not None:
        equipement["etat"] = nouvel_etat
    else:
        print(f"Equipement {identifiant} introuvable")

def compter_par_etat(parc):
    compteurs={}
    for equipement in parc:
        etat = equipement["etat"]
        compteurs[etat]=compteurs.get(etat,0)+1
    return compteurs

def main():
    parc=[]
    equipement1 = creer_equipement("E01", "Ordinateur")
    equipement2 = creer_equipement("E02", "Ordinateur")
    equipement3 = creer_equipement("E03", "Imprimante")
    equipement4 = creer_equipement("E04", "Routeur")
    
    ajouter_equipement(parc, equipement1)
    ajouter_equipement(parc, equipement2)
    ajouter_equipement(parc, equipement3)
    ajouter_equipement(parc, equipement4)
   
    print("=== Liste des équipements ===")
    afficher_parc(parc)
    print("\n=== Modification de l'état ===")

    changer_etat(parc, "E03", "en panne")
    changer_etat(parc, "E99", "en panne")

    print("\n=== Statistiques par état ===")
    print(compter_par_etat(parc))

if __name__ == "__main__":
    main()

   