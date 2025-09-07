"""
Règles pour les effets secondaires :
Chirurgie :

Effet secondaire courant : Douleur.
Si la "Durée du Traitement" dépasse 5 mois, ajouter Fatigue.
Radiothérapie :

Effet secondaire courant : Fatigue.
Si la texture moyenne dépasse 15, ajouter Rougeurs cutanées.
Si la périmètre moyen dépasse 120, ajouter Irritations.
Chimiothérapie :

Effet secondaire courant : Nausées.
Si la aire moyenne dépasse 1000, ajouter Perte de cheveux.
Si la compacité moyenne dépasse 0.2, ajouter Anémie.
Hormonothérapie :

Effet secondaire courant : Bouffées de chaleur.
Si la concavité moyenne dépasse 0.2, ajouter Douleurs articulaires.
Si la Durée du Traitement est inférieure à 4 mois, ajouter Insomnie.
"""
import pandas as pd

# Charger le fichier Excel
file_path = 'Cancer_de_sein_last_update_3.xlsx'  
df = pd.read_excel(file_path)

"""# Enlever la chaîne "mois", nettoyer les espaces, remplacer les virgules par des points, et convertir en float
df['Durée du Traitement'] = df['Durée du Traitement'].str.replace('mois', '')  # Enlever "mois"
df['Durée du Traitement'] = df['Durée du Traitement'].str.strip()  # Enlever les espaces inutiles
df['Durée du Traitement'] = df['Durée du Traitement'].str.replace(',', '.')  # Remplacer les virgules par des points
df['Durée du Traitement'] = df['Durée du Traitement'].astype(float)  # Convertir en float"""

# Fonction pour appliquer les règles de traitement
def appliquer_regles(row):
    effets_secondaires = []
    
    traitement = row['Traitement Reçu']
    duree_traitement = row['Durée du Traitement']
    texture_moyenne = row['texture moyenne']
    perimetre_moyen = row['périmètre moyen']
    aire_moyenne = row['aire moyenne']
    compacite_moyenne = row['compacité moyenne']
    concavite_moyenne = row['concavité moyenne']

    # Règles pour Chirurgie
    if 'Chirurgie' in traitement:
        effets_secondaires.append('Douleur')
        if duree_traitement > 5:
            effets_secondaires.append('Fatigue')

    # Règles pour Radiothérapie
    elif 'Radiothérapie'in traitement :
        effets_secondaires.append('Fatigue')
        if texture_moyenne > 15:
            effets_secondaires.append('Rougeurs cutanées')
        if perimetre_moyen > 120:
            effets_secondaires.append('Irritations')

    # Règles pour Chimiothérapie
    elif 'Chimiothérapie'in traitement :
        effets_secondaires.append('Nausées')
        if aire_moyenne > 1000:
            effets_secondaires.append('Perte de cheveux')
        if compacite_moyenne > 0.2:
            effets_secondaires.append('Anémie')

    # Règles pour Hormonothérapie
    elif 'Hormonothérapie'in traitement :
        effets_secondaires.append('Bouffées de chaleur')
        if concavite_moyenne > 0.2:
            effets_secondaires.append('Douleurs articulaires')
        if duree_traitement < 4:
            effets_secondaires.append('Insomnie')

    # Joindre tous les effets secondaires en une seule chaîne de texte
    return ', '.join(effets_secondaires)

# Appliquer les règles à chaque ligne du dataframe
df['Effets Secondaires'] = df.apply(appliquer_regles, axis=1)

# Sauvegarder le fichier modifié
df.to_excel('Cancer_de_sein_update_15_10_24.xlsx', index=False)

print("Traitement terminé. Le fichier modifié a été sauvegardé sous le nom 'Cancer_de_sein_update_15_10_24.xlsx'.")
